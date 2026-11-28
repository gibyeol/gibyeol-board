/* Nadri trip simulator — prototype engine (draft, not on the site).
   Design: trendmin-threads ops/review/simulator-design-draft-2026-11-29.md (owner: "6가지 사항에 대해서는 전부 추천대로 일단 진행해서 프로토타입 만들고" [7eb4ec94#5589]).
   Pure rules, no AI call: answers -> score half-day modules -> 3 different plans.
   Works in the browser (window.NadriSim) and in node (module.exports) for the diversity test. */
(function (root) {
  'use strict';

  // area -> cluster, so one day stays in one part of the city (filled from modules' "area"; unknown areas get their own cluster)
  var CLUSTER = {};
  function cluster(m) { return m.cluster || CLUSTER[m.area] || m.area || 'x'; }

  var PACE_SLOTS = { slow: 2, normal: 3, full: 4 };
  var SLOT_ORDER = ['morning', 'afternoon', 'evening'];

  // Q1 answer -> number of days and the shape of first/last day
  var DAYS = { day: 1, '2': 2, '3': 3, '4': 4, '5-6': 5, '7-9': 7, '10+': 10 };

  function slotsForDay(i, n, pace, opt) {
    var k = PACE_SLOTS[pace] || 3;
    if (n > 1 && i === 0 && !opt.arriveEarly) k = Math.max(1, k - 1);       // arrival day: start in the afternoon
    if (n > 1 && i === n - 1 && !opt.leaveLate) k = Math.max(1, k - 2);     // last day: a morning, then the airport
    if (opt.rest && k > 2) k -= 1;                                          // "쉬는 시간 넣기"
    return k;
  }

  function seeded(seed) { // tiny deterministic random so the same answers give the same plans
    var s = 0; for (var i = 0; i < seed.length; i++) s = (s * 31 + seed.charCodeAt(i)) >>> 0;
    return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  }

  // why a module was picked: list of reason codes (rendered as text by the page)
  function score(m, a, opt) {
    var why = [], s = 0;
    var hit = (m.tags || []).filter(function (t) { return a.tags.indexOf(t) >= 0; });
    if (hit.length) { s += 4 * hit.length; why.push({ k: 'tag', v: hit }); }
    if (a.visit === 'first' && m.first_timer) { s += 2; why.push({ k: 'first' }); }
    if (a.visit !== 'first' && m.repeat_ok) { s += 2; why.push({ k: 'repeat' }); }
    if (a.visit === 'many' && m.first_timer && !m.repeat_ok) s -= 4;
    var f = m.fit && m.fit[a.who];
    if (f && f.ok === true) { s += 1.5; why.push({ k: 'who' }); }
    if ((a.who === 'kids' || a.who === 'seniors' || opt.lessWalk) && m.walk === 3) s -= 3;
    if (a.pace === 'full' && m.walk === 3) s += 0.5;
    if (opt.crowdAvoid && m.crowded) s -= 2;
    if (opt.night && (m.slot || []).indexOf('evening') >= 0) s += 1;
    if (opt.rain && m.indoor === true) s += 1;
    return { s: s, why: why };
  }

  function allowed(m, a, opt) {
    var f = m.fit && m.fit[a.who];
    if (f && f.ok === false) return false;
    if ((opt.avoid || []).some(function (t) { return (m.tags || []).indexOf(t) >= 0; })) return false;
    if ((opt.skip || []).indexOf(m.id) >= 0) return false;
    if (opt.wheelchair && m.steps === true) return false;
    return true;
  }

  // build one plan. mode: 'interest' | 'compact' | 'mix'
  function plan(mods, a, opt, mode, used) {
    var n = DAYS[a.days] || 3, rnd = seeded(JSON.stringify(a) + mode);
    var pool = mods.filter(function (m) { return allowed(m, a, opt); }).map(function (m) {
      var r = score(m, a, opt);
      return { m: m, s: r.s + rnd() * 0.6, why: r.why };
    });
    // plans should differ from each other: modules already used as anchors in earlier plans lose points
    pool.forEach(function (p) { if (used[p.m.id]) p.s -= (mode === 'mix' ? 3 : 1.5) * used[p.m.id]; });
    var taken = {}, days = [];
    var chosen = (opt.must || []); // [{id, day, slot}]
    for (var d = 0; d < n; d++) {
      var k = slotsForDay(d, n, a.pace, opt), blocks = [];
      chosen.filter(function (c) { return c.day === d + 1; }).forEach(function (c) {
        var p = pool.find(function (q) { return q.m.id === c.id; });
        if (p && !taken[p.m.id]) { taken[p.m.id] = 1; blocks.push({ m: p.m, why: [{ k: 'must' }], slot: c.slot }); }
      });
      var avail = pool.filter(function (p) { return !taken[p.m.id]; }).sort(function (x, y) { return y.s - x.s; });
      if (!avail.length && !blocks.length) break;
      var anchorCluster = blocks.length ? cluster(blocks[0].m) : (avail[0] ? cluster(avail[0].m) : null);
      while (blocks.length < k) {
        avail = pool.filter(function (p) { return !taken[p.m.id]; });
        if (!avail.length) break;
        avail.forEach(function (p) {
          p.t = p.s;
          var same = cluster(p.m) === anchorCluster;
          if (mode === 'compact') p.t += same ? 6 : -2;
          else if (mode === 'interest') p.t += same ? 1.5 : 0;
          else p.t += same ? 3 : 0;
          if (mode === 'mix' && !p.why.some(function (w) { return w.k === 'tag'; }) && same) p.t += 2.5; // one "you didn't pick it, but it's next door"
        });
        avail.sort(function (x, y) { return y.t - x.t; });
        var pick = avail[0];
        // mix: at most one non-picked-interest module per day
        if (mode === 'mix' && blocks.some(function (b) { return b.extra; }) && !pick.why.some(function (w) { return w.k === 'tag'; })) {
          var alt = avail.find(function (p) { return p.why.some(function (w) { return w.k === 'tag'; }); });
          if (alt) pick = alt;
        }
        taken[pick.m.id] = 1;
        var extra = mode === 'mix' && !pick.why.some(function (w) { return w.k === 'tag'; });
        blocks.push({ m: pick.m, why: extra ? [{ k: 'near' }] : pick.why, extra: extra });
      }
      // order inside the day by slot fit (morning first, evening last)
      blocks.forEach(function (b, i) {
        var sl = b.slot || null, opts = b.m.slot || SLOT_ORDER;
        b.order = sl ? SLOT_ORDER.indexOf(sl) : (opts.length === 1 ? SLOT_ORDER.indexOf(opts[0]) : (opts.indexOf('evening') >= 0 && opts.indexOf('morning') < 0 ? 2 : (opts.indexOf('morning') >= 0 && opts.indexOf('evening') < 0 ? 0 : 1))) + i * 0.01;
      });
      blocks.sort(function (x, y) { return x.order - y.order; });
      days.push({ day: d + 1, blocks: blocks });
    }
    return { mode: mode, days: days };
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

  function ids(p) { var r = []; p.days.forEach(function (d) { d.blocks.forEach(function (b) { r.push(b.m.id); }); }); return r; }
  // share of modules in A that are not in B (same day count compared by the shorter plan)
  function diff(pa, pb) {
    var a = ids(pa), b = ids(pb); if (!a.length) return 0;
    var nb = {}; b.forEach(function (x) { nb[x] = 1; });
    return a.filter(function (x) { return !nb[x]; }).length / a.length;
  }

  var api = { plans: plans, diff: diff, ids: ids, setClusters: function (c) { CLUSTER = c; }, DAYS: DAYS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.NadriSim = api;
})(this);
