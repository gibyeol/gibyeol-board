/* Nadri cookie consent (2026-11-26). Affiliate scripts listed in window.NADRI_DEFER load only after "Accept".
   Since 2026-12-01 the build puts this script only on pages with an affiliate script, plus the privacy page (reset link).
   "Reject", or a Global Privacy Control signal, keeps them off. Choice is stored in localStorage only. */
(function () {
  var KEY = 'nadri-consent', box = null;
  var cfg = document.getElementById('nadri-consent-cfg');
  function load() {
    (window.NADRI_DEFER || []).forEach(function (src) {
      if (document.querySelector('script[src="' + src + '"]')) return;
      var s = document.createElement('script'); s.async = true; s.src = src; document.body.appendChild(s);
    });
  }
  function hide() { if (box) { box.remove(); box = null; } }
  function choose(v) { try { localStorage.setItem(KEY, v); } catch (e) {} hide(); if (v === 'yes') load(); }
  function show() {
    if (box || !cfg) return;
    box = document.createElement('div');
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-live', 'polite');
    // A band at the very top of the page, in the normal flow: it never floats over the text or an ad (AdSense
    // 1346295 accidental clicks; owner chose the top band 2026-12-12 [7eb4ec94#10428]).
    box.style.cssText = 'position:relative;margin:0;background:#fff;color:#1f2328;border-bottom:1px solid #c9ccd1;padding:12px max(16px, calc((100% - 720px) / 2));font-size:14px;line-height:1.5;display:flex;flex-wrap:wrap;gap:10px;align-items:center';
    var p = document.createElement('p'); p.style.cssText = 'margin:0;flex:1 1 280px';
    p.textContent = cfg.dataset.text + ' ';
    var a = document.createElement('a'); a.href = cfg.dataset.privacy; a.textContent = cfg.dataset.more; p.appendChild(a);
    function btn(label, v, primary) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = label;
      // Same look for both choices: no "false hierarchy" dark pattern (strategy doc; e-commerce law).
      b.style.cssText = 'font:inherit;padding:8px 14px;border-radius:8px;cursor:pointer;border:1px solid #1f2328;background:#fff;color:#1f2328;min-width:84px';
      b.addEventListener('click', function () { choose(v); }); return b;
    }
    // Both buttons in one group so they wrap together on a phone (never one beside the text, one below).
    var g = document.createElement('div'); g.style.cssText = 'display:flex;gap:10px;flex-wrap:wrap';
    g.appendChild(btn(cfg.dataset.reject, 'no', false)); g.appendChild(btn(cfg.dataset.accept, 'yes', true));
    box.appendChild(p); box.appendChild(g);
    // After the "skip to content" link, so that link stays the first thing the Tab key reaches.
    var skip = document.querySelector('body > a.skip');
    document.body.insertBefore(box, skip ? skip.nextSibling : document.body.firstChild);
  }
  var v = null; try { v = localStorage.getItem(KEY); } catch (e) {}
  // Nothing to load on this page (privacy page, kept for the reset link): no box until the reader asks for it.
  var need = (window.NADRI_DEFER || []).length > 0;
  if (v === 'yes') load();
  else if (v !== 'no') { if (navigator.globalPrivacyControl) { try { localStorage.setItem(KEY, 'no'); } catch (e) {} } else if (need) show(); }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('a[href="#consent-reset"]');
    if (!t) return; e.preventDefault(); try { localStorage.removeItem(KEY); } catch (e2) {} show(); if (box) { box.scrollIntoView(); var f = box.querySelector("button"); if (f) f.focus(); }
  });
})();
