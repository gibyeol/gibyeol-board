/* Example-name buttons under the name tool (2026-12-02, owner [7eb4ec94#8641]): one tap fills the box and shows the result.
   Names are the tool's own placeholder examples (general names, not real people). */
(function () {
  var box = document.querySelector('.namer-ex');
  if (!box) return;
  // put the buttons right under the name box (the tool draws its form after this script may run)
  function place() { var f = document.querySelector('.namer-form'); if (f) { f.parentNode.insertBefore(box, f.nextSibling); return true; } return false; }
  if (!place()) { var n = 0, iv = setInterval(function () { if (place() || ++n > 40) clearInterval(iv); }, 100); }
  box.getAttribute('data-ex').split('|').forEach(function (n) {
    var b = document.createElement('button');
    b.type = 'button'; b.textContent = n;
    b.addEventListener('click', function () {
      var i = document.getElementById('namer-in'), f = i && i.form;
      if (!i || !f) return;
      i.value = n;
      if (f.requestSubmit) f.requestSubmit(); else f.querySelector('button[type=submit]').click();
      i.scrollIntoView({behavior: 'smooth', block: 'start'});
    });
    box.appendChild(b);
  });
})();
