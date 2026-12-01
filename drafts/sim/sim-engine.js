/* Nadri trip simulator — prototype engine (draft, not on the site).
   Design: trendmin-threads ops/review/simulator-design-draft-2026-11-29.md (owner: "6가지 사항에 대해서는 전부 추천대로 일단 진행해서 프로토타입 만들고" [7eb4ec94#5589]).
   Pure rules, no AI call: answers -> score half-day modules -> 3 different plans.
   v3 (2026-11-29 night): no long-walk exclusion by who [7eb4ec94#6197]; answer tags include official activity categories (o_*) [7eb4ec94#6197].
   v2 after independent review (2026-11-29): last day = slow morning only, max 2 areas a day (1 on arrival),
   rest at most once a day and never alone, short modules come with a partner, honest reasons, short plans reported.
   Works in the browser (window.NadriSim) and in node (module.exports). */
(function (root) {
  'use strict';

  var CLUSTER = {};
  function cluster(m) { return m.cluster || CLUSTER[m.id] || CLUSTER[m.area] || m.area || 'x'; }
  function isAny(c) { return c === 'any'; }
  function fitOk(m, who) { var f = m.fit && m.fit[who]; if (!f) return null; return f.ok !== undefined ? f.ok : f.value; }
  function hasTag(p) { return p.why.some(function (w) { return w.k === 'tag'; }); }

  var SLOT_ORDER = ['morning', 'afternoon', 'evening'];
  var DAYS = { day: 1, '2': 2, '3': 3, '4': 4, '5-6': 5, '7-9': 7, '10+': 10 };
  var LAST_ID = 'slow-last-morning';

  // the time slots one day has: pace decides how many, arrival/last day remove some
  function slotsForDay(i, n, pace, opt) {
    var s = pace === 'full' ? ['morning', 'afternoon', 'afternoon', 'evening']
          : pace === 'slow' ? (opt.night ? ['afternoon', 'evening'] : ['morning', 'afternoon'])
          : ['morning', 'afternoon', 'evening'];
    if (opt.rest && s.length > 2) s.splice(s.indexOf('afternoon'), 1);
    if (n > 1 && i === 0 && !opt.arriveEarly) s = s.filter(function (x) { return x !== 'morning'; });
    if (n > 1 && i === n - 1) s = opt.leaveLate ? ['morning', 'afternoon'] : ['morning'];
    if (!s.length) s = ['afternoon'];
    return s;
  }

  function seeded(seed) {
    var s = 0; for (var i = 0; i < seed.length; i++) s = (s * 31 + seed.charCodeAt(i)) >>> 0;
    return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  }

  function score(m, a, opt) {
    var why = [], s = 0;
    if (m.rest) { // rest modules: only the rest reason
      s = (a.pace === 'slow' || opt.rest || a.tags.indexOf('rest') >= 0 || a.tags.indexOf('o_rest') >= 0) ? 5 : 0;
      return { s: s, why: [{ k: 'rest' }] };
    }
    var hit = (m.tags || []).filter(function (t) { return a.tags.indexOf(t) >= 0; });
    if (hit.length) { s += 6 * hit.length; why.push({ k: 'tag', v: hit }); }
    if (a.visit === 'first' && m.first_timer) { s += 1; why.push({ k: 'first' }); }
    if (a.visit !== 'first' && m.repeat_ok) { s += 2; why.push({ k: 'repeat' }); }
    if (a.visit === 'many' && m.first_timer && !m.repeat_ok) s -= 4;
    if (fitOk(m, a.who) === true) { s += 1.5; why.push({ k: 'who' }); }
    // long walks: no score cut for anyone — shown with a clear '많이 걸어요' mark instead (owner: "어르신한테도 아무한테도 빼지말고 그런 특징이 있으면 표시만 눈에 잘 들어오게" [7eb4ec94#6197])
    if (a.pace === 'full' && m.walk === 3) s += 0.5;
    if (opt.night && (m.slot || []).indexOf('evening') >= 0) s += 1;
    if (opt.rain && m.indoor === true) s += 2;
    var mo = month(opt);
    if ((mo === 12 || mo <= 2) && (m.tags || []).indexOf('han_river') >= 0 && m.indoor !== true && (m.slot || []).indexOf('evening') >= 0) s -= 3; // cold riverside evenings in winter
    return { s: s, why: why };
  }

  function month(opt) { return opt.month || (new Date().getMonth() + 1); }
  function allowed(m, a, opt) {
    if (fitOk(m, a.who) === false) return false;
    if (m.months && m.months.indexOf(month(opt)) < 0) return false; // e.g. a fountain that does not run in winter
    var must = (opt.must || []).some(function (c) { return c.id === m.id; });
    if (m.requires && !must) return false;                        // e.g. a concert ticket: not asked yet
    if ((opt.avoid || []).some(function (t) { return (m.tags || []).indexOf(t) >= 0; })) return false;
    if ((opt.skip || []).indexOf(m.id) >= 0) return false;
    if (opt.lessWalk && m.walk === 3 && !must) return false; // only when the traveller turns on '많이 걷는 곳 빼기' themselves [7eb4ec94#6197]
    return true;
  }

  function plan(mods, a, opt, mode, used) {
    var n = DAYS[a.days] || 3, rnd = seeded(JSON.stringify(a) + mode);
    var pool = mods.filter(function (m) { return allowed(m, a, opt); }).map(function (m) {
      var r = score(m, a, opt);
      return { m: m, base: r.s, s: r.s + rnd() * 0.6, why: r.why };
    });
    pool.forEach(function (p) { if (used[p.m.id] && !p.m.rest) p.s -= (mode === 'mix' ? 5 : 3) * used[p.m.id]; });
    var taken = {}, days = [], places = {};
    for (var d = 0; d < n; d++) {
      var isLast = n > 1 && d === n - 1, isFirst = n > 1 && d === 0;
      var free = slotsForDay(d, n, a.pace, opt), blocks = [], areas = [];
      var areaCap = isFirst && !opt.arriveEarly ? 1 : 2;
      // last day without "출발이 늦어요": a slow morning near where you sleep, then the airport (first-trip.md:78)
      if (isLast && !opt.leaveLate) {
        var lm = mods.find(function (m) { return m.id === LAST_ID; });
        if (lm) blocks.push({ m: lm, why: [{ k: 'last' }], slot: 'morning', order: 0 });
        days.push({ day: d + 1, blocks: blocks, last: true });
        continue;
      }
      var slotFor = function (m) {
        var ms = m.slot && m.slot.length ? m.slot : SLOT_ORDER;
        var ok = ms.filter(function (x) { return free.indexOf(x) >= 0; });
        if (!ok.length) return null;
        ok.sort(function (x, y) { return free.filter(function (f) { return f === x; }).length - free.filter(function (f) { return f === y; }).length; });
        return ok[0];
      };
      var areaOk = function (m) { var c = cluster(m); return isAny(c) || areas.indexOf(c) >= 0 || areas.length < areaCap; };
      // A -> B -> A in time order means going back across town: refuse it
      var wouldABA = function (m) {
        var c = cluster(m); if (isAny(c)) return false;
        var ar = areas.slice(); if (areas.indexOf(c) < 0) ar.push(c);
        var key = function (sl, cc) { return SLOT_ORDER.indexOf(sl) + (ar.indexOf(cc) + 1) * 0.01; };
        var seq = blocks.map(function (b) { return [key(b.slot, cluster(b.m)), cluster(b.m)]; }).concat([[key(slotFor(m), c), c]]);
        seq.sort(function (x, y) { return x[0] - y[0]; });
        var run = []; seq.forEach(function (s) { if (!isAny(s[1]) && run[run.length - 1] !== s[1]) run.push(s[1]); });
        return run.length !== run.filter(function (x, i) { return run.indexOf(x) === i; }).length;
      };
      var restInDay = function () { return blocks.some(function (b) { return b.m.rest; }); };
      var okDay = function (p) {
        if (p.m.place && (places[p.m.place] || blocks.some(function (b) { return b.m.place === p.m.place; }))) return false;
        if (taken[p.m.id] || dayskip[p.m.id] || p.m.id === LAST_ID || !slotFor(p.m) || !areaOk(p.m) || wouldABA(p.m)) return false;
        if (p.m.rest && (isFirst || restInDay() || n === 1 || !blocks.some(function (b) { return !b.m.rest; }) || p.base <= 0)) return false; // rest: not on arrival day, once a day, after something
        if ((p.m.tags || []).indexOf('palace_history') >= 0 && blocks.filter(function (b) { return (b.m.tags || []).indexOf('palace_history') >= 0; }).length >= 2) return false; // at most 2 palace stops a day
        if (p.m.pair_with && p.m.pair_with.length) { // a short stop needs a partner the same day
          var inDay = blocks.some(function (b) { return p.m.pair_with.indexOf(b.m.id) >= 0; });
          var left = free.slice(); left.splice(left.indexOf(slotFor(p.m)), 1);
          var canAdd = pool.some(function (q) { return !taken[q.m.id] && p.m.pair_with.indexOf(q.m.id) >= 0 && (q.m.slot || SLOT_ORDER).some(function (x) { return left.indexOf(x) >= 0; }) && areaOk(q.m); });
          if (!inDay && !canAdd) return false;
        }
        return true;
      };
      (opt.must || []).filter(function (c) { return c.day === d + 1; }).forEach(function (c) {
        var p = pool.find(function (q) { return q.m.id === c.id; });
        var sl = p && (c.slot && free.indexOf(c.slot) >= 0 ? c.slot : slotFor(p.m));
        if (p && !taken[p.m.id] && sl) { taken[p.m.id] = 1; free.splice(free.indexOf(sl), 1); if (!isAny(cluster(p.m)) && areas.indexOf(cluster(p.m)) < 0) areas.push(cluster(p.m)); blocks.push({ m: p.m, why: [{ k: 'must' }], slot: sl }); }
      });
      var needPartner = null, dayskip = {};
      while (free.length) {
        var avail = pool.filter(okDay);
        if (!avail.length) break;
        var anchor = areas[0] || null;
        avail.forEach(function (p) {
          p.t = p.s;
          var c = cluster(p.m), same = anchor && (c === anchor || isAny(c));
          if (mode === 'compact') p.t += same ? 6 : (anchor ? -2 : 0);
          else if (mode === 'interest') p.t += same ? 1.5 : 0;
          else p.t += same ? 3 : 0;
          if (mode === 'mix' && !hasTag(p) && !p.m.rest && same && !isAny(c)) p.t += 2.5;
          if (needPartner && needPartner.indexOf(p.m.id) >= 0) p.t += 20;
        });
        avail.sort(function (x, y) { return y.t - x.t; });
        var pick = avail[0];
        if (mode === 'mix' && blocks.some(function (b) { return b.extra; }) && !hasTag(pick)) {
          var alt = avail.find(function (p) { return hasTag(p) || p.m.rest; });
          if (alt) pick = alt;
        }
        var sl = slotFor(pick.m), c = cluster(pick.m);
        taken[pick.m.id] = 1; free.splice(free.indexOf(sl), 1);
        if (!isAny(c) && areas.indexOf(c) < 0) areas.push(c);
        var prev = blocks.length ? blocks[blocks.length - 1].m : null;
        var why = pick.why;
        var extra = mode === 'mix' && !hasTag(pick) && !pick.m.rest;
        if (extra) why = [{ k: prev && !isAny(c) && cluster(prev) === c ? 'near' : 'other' }];
        if (!why.length) why = [{ k: 'fill' }];
        var lonely = pick.m.pair_with && !blocks.some(function (b) { return pick.m.pair_with.indexOf(b.m.id) >= 0; });
        blocks.push({ m: pick.m, why: why, extra: extra, slot: sl });
        if (lonely) { // place its partner right away, or take the short stop back out
          var mates = pool.filter(function (q) { return pick.m.pair_with.indexOf(q.m.id) >= 0 && okDay(q); }).sort(function (x, y) { return y.s - x.s; });
          if (mates.length) {
            var q = mates[0], qs = slotFor(q.m); taken[q.m.id] = 1; free.splice(free.indexOf(qs), 1);
            if (!isAny(cluster(q.m)) && areas.indexOf(cluster(q.m)) < 0) areas.push(cluster(q.m));
            blocks.push({ m: q.m, why: (hasTag(q) ? q.why : []).concat([{ k: cluster(q.m) === c ? 'pair' : 'pairnear' }]), slot: qs });
          } else {
            blocks.pop(); free.push(sl); dayskip[pick.m.id] = 1; delete taken[pick.m.id];
            if (!blocks.some(function (b) { return cluster(b.m) === c; })) areas.splice(areas.indexOf(c), 1);
          }
        }
      }
      // order: by time slot, then keep the same area together
      blocks.forEach(function (b) { b.order = SLOT_ORDER.indexOf(b.slot) + (areas.indexOf(cluster(b.m)) + 1) * 0.01 + (b.m.rest ? 0.5 : 0); });
      blocks.sort(function (x, y) { return x.order - y.order; });
      // a day that is only a rest block is not a day out
      if (blocks.length && blocks.every(function (b) { return b.m.rest; })) blocks = [];
      if (!blocks.length) break;
      blocks.forEach(function (b) { if (b.m.place) places[b.m.place] = 1; });
      days.push({ day: d + 1, blocks: blocks });
    }
    return { mode: mode, days: days, asked: n, built: days.length };
  }

  function plans(mods, a, opt) {
    opt = opt || {};
    var used = {}, out = [];
    ['interest', 'compact', 'mix'].forEach(function (mode) {
      var p = plan(mods, a, opt, mode, used);
      p.days.forEach(function (d) { d.blocks.forEach(function (b) { used[b.m.id] = (used[b.m.id] || 0) + 1; }); });
      out.push(p);
    });
    return out;
  }

  function ids(p, upto) {
    var r = [];
    p.days.forEach(function (d) { if (upto && d.day > upto) return; d.blocks.forEach(function (b) { if (!b.m.rest) r.push(b.m.id); }); });
    return r;
  }
  // share of non-rest modules in A that are not in B, comparing the first `upto` days
  function diff(pa, pb, upto) {
    var a = ids(pa, upto), b = ids(pb, upto); if (!a.length) return 0;
    var nb = {}; b.forEach(function (x) { nb[x] = 1; });
    return a.filter(function (x) { return !nb[x]; }).length / a.length;
  }

  var api = { plans: plans, diff: diff, ids: ids, setClusters: function (c) { CLUSTER = c; }, DAYS: DAYS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.NadriSim = api;
})(this);
