/* Kirchen-Fahrplan: Wochen, Touren, Häkchen und Karten (Daten in kirchen-daten.js) */
(function () {
  "use strict";
  var D = window.KIRCHEN; if (!D) return;
  var KEY = "annika.kirchen.v1", st = {}, filter = "alle";
  try { st = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) {}
  var TYP = { mini: ["🟢", "Piccolina", "pino"], spazier: ["🟡", "Passeggiata", "sun"], giro: ["🟠", "Gran Giro", "tiber"], maratona: ["🔴", "Maratona", "terra"], ausflug: ["🚗", "Ausflug", ""] };
  var TAG = { Mi: "Mi, ab 17 Uhr", Sa: "Sa, ab 9 Uhr", So: "So, ab 16 Uhr" }, MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
  var $ = function (i) { return document.getElementById(i); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function id(k) { return k[1] + "," + k[2]; }
  function day(s) { var p = s.split("-"); return +p[2] + "." + +p[1] + "."; }
  function plus(s, n) { var p = s.split("-"), d = new Date(+p[0], p[1] - 1, +p[2] + n); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function done(t) { return t.k.filter(function (i) { return st[id(D.k[i])]; }).length; }
  function dauer(m) { var h = Math.floor(m / 60), r = m % 60; return (h ? h + " Std." : "") + (r ? (h ? " " : "") + r + " Min." : ""); }
  function gm(k) { return "https://www.google.com/maps/search/?api=1&query=" + k[1] + "," + k[2]; }
  function routes(t) {
    var P = t.k.map(function (i) { return id(D.k[i]); }), out = [], i = 0;
    while (i < P.length - 1) { var s = P.slice(i, i + 11); out.push(s); i += 10; }
    return out.map(function (s, n) {
      var u = "https://www.google.com/maps/dir/?api=1&origin=" + s[0] + "&destination=" + s[s.length - 1] + "&travelmode=" + (t.typ === "ausflug" ? "driving" : "walking") + (s.length > 2 ? "&waypoints=" + s.slice(1, -1).join("%7C") : "");
      return '<a class="btn small' + (n ? "" : " primary") + '" href="' + esc(u) + '" target="_blank" rel="noopener">🗺️ Route' + (out.length > 1 ? " Teil " + (n + 1) : "") + "</a>";
    }).join(" ");
  }
  function church(k) {
    var x = [k[3], k[4] ? "🕘 " + k[4] : "", k[5] ? "✝️ " + k[5] : ""].filter(Boolean).map(esc).join(" · ");
    return '<li><label><input type="checkbox" data-k="' + id(k) + '"' + (st[id(k)] ? " checked" : "") + "><span>" + (k[3] ? "<strong>" + esc(k[0]) + "</strong>" : esc(k[0])) + (x ? '<small class="kinfo">' + x + "</small>" : "") + '</span></label><a class="gm" href="' + esc(gm(k)) + '" target="_blank" rel="noopener" aria-label="' + esc(k[0]) + ' in Google Maps">📍</a></li>';
  }
  var T = []; D.w.forEach(function (w) { w.t.forEach(function (t) { t.i = T.length; T.push(t); }); });
  function head(t) {
    var y = TYP[t.typ], n = done(t);
    return '<summary><span class="stamp"><b>' + +t.d.split("-")[2] + "</b>" + MON[t.d.split("-")[1] - 1].slice(0, 3) + " · " + t.tag + '</span><span class="day-title"><h3>' + (n === t.k.length ? "✅ " : "") + esc(t.n) + '</h3><ul class="chips"><li class="chip ' + y[2] + '">' + y[0] + " " + y[1] + '</li><li class="chip">⛪ ' + n + "/" + t.k.length + '</li><li class="chip">🕐 ca. ' + dauer(t.min) + "</li></ul></span></summary>";
  }
  function card(t) { return '<details class="day tour" data-t="' + t.i + '">' + head(t) + '<div class="day-body"></div></details>'; }
  function body(t) {
    var h = t.h, a = t.typ === "ausflug";
    return '<p class="hint">' + TAG[t.tag] + " · " + (a ? "🚗 ca. " : "🚶 ca. ") + String(t.km).replace(".", ",") + " km" + (a ? " Luftlinie mit Zuschlag. Am besten mit Auto oder Roller, mit Bus und Bahn eher einen ganzen Tag einplanen." : "") + " · " + (h[2] ? "Ⓜ️ " : "🚆 ") + "nächste Station am Start: <strong>" + esc(h[0]) + "</strong>, ca. " + String(h[1]).replace(".", ",") + ' km</p><div class="daymap" role="region" aria-label="Karte der Tour"></div><ul class="todo kliste">' + t.k.map(function (i) { return church(D.k[i]); }).join("") + '</ul><p class="more">' + routes(t) + ' <button type="button" class="btn small" data-all="' + t.i + '">✅ Alle besucht</button></p>';
  }
  function map(box, t) {
    if (typeof L === "undefined") { box.hidden = true; return; }
    var m = L.map(box, { scrollWheelZoom: false }), b = [];
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 19, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(m);
    if (t.l) { L.polyline(t.l, { color: "#fff", weight: 9 }).addTo(m); L.polyline(t.l, { color: "#d9572b", weight: 5 }).addTo(m); }
    t.k.forEach(function (i, n) {
      var k = D.k[i]; b.push([k[1], k[2]]);
      L.marker([k[1], k[2]], { title: k[0], icon: L.divIcon({ className: "pin-wrap", iconSize: [28, 28], iconAnchor: [14, 14], html: '<span class="pin num-pin" style="--c:#d9572b"><b class="num">' + (n + 1) + "</b></span>" }) }).bindPopup("<strong>" + (n + 1) + ". " + esc(k[0]) + "</strong>").addTo(m);
    });
    m.fitBounds(b, { padding: [30, 30], maxZoom: 17 });
  }
  function weekHtml(w) {
    var l = day(w.w) + "–" + day(plus(w.w, 6)), t = w.t.filter(function (x) { return filter === "alle" || (filter === "offen" ? done(x) < x.k.length : x.typ === filter); });
    if (w.pause) return filter === "alle" ? '<div class="infobox">😴 <strong>' + l + "</strong> " + esc(w.pause) + "</div>" : "";
    if (w.joker) return filter === "alle" ? '<div class="infobox">🃏 <strong>' + l + " Joker-Woche:</strong> Nichts geplant. Hol nach, was zu war, oder mach frei.</div>" : "";
    if (w.finale) return filter === "alle" ? '<div class="infobox">🏆 <strong>' + l + ' Finale:</strong> <a href="#finale">die Sieben-Kirchen-Wallfahrt</a></div>' : "";
    return t.length ? '<h4 class="kwoche">Woche ' + l + '</h4>' + t.map(card).join("") : "";
  }
  function heute() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function list() {
    var M = {}, O = [], now = heute().slice(0, 7), h = "";
    D.w.forEach(function (w) { var k = w.w.slice(0, 7); if (!M[k]) { M[k] = []; O.push(k); } M[k].push(w); });
    O.forEach(function (k) {
      var x = M[k].map(weekHtml).join(""); if (!x) return;
      var n = 0, a = 0; M[k].forEach(function (w) { w.t.forEach(function (t) { n += t.k.length; a += done(t); }); });
      h += '<details class="kmonat"' + (k === now || (now < O[0] && k === O[0]) ? " open" : "") + "><summary><strong>" + MON[k.slice(5) - 1] + " " + k.slice(0, 4) + '</strong> <span class="muted" data-m="' + k + '">⛪ ' + a + " von " + n + "</span></summary>" + x + "</details>";
    });
    $("k-liste").innerHTML = h || '<p class="hint">Hier ist gerade nichts offen.</p>';
  }
  function sollText(n) {
    var a = D.k.length;
    var h = heute(), soll = 0; T.forEach(function (t) { if (t.d < h) soll += t.k.length; });
    $("k-soll").textContent = n >= a ? "🏆 Geschafft! Alle Kirchen auf der Liste. Brava!" : n === 0 && !soll ? "Los geht es am 13. Januar 2027 mit drei Kirchen." : n >= soll ? "Du liegst im Plan" + (n > soll ? " und bist " + (n - soll) + " voraus" : "") + ". 🎉" : (soll - n) + " hinter dem Plan. Kein Stress, dafür gibt es Joker-Wochen.";
  }
  function stand() {
    var n = D.k.filter(function (k) { return st[id(k)]; }).length, a = D.k.length;
    $("k-zahl").textContent = n + " von " + a + " Kirchen"; $("k-balken").style.width = (n / a * 100) + "%";
    sollText(n);
    var h = heute();
    var w = D.w.filter(function (w) { return plus(w.w, 6) >= h && w.t.length; })[0];
    $("k-next").innerHTML = w ? w.t.map(card).join("") : '<p class="hint">Keine Tour mehr übrig.</p>';
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function sync() {
    var n = D.k.filter(function (k) { return st[id(k)]; }).length;
    document.querySelectorAll("details.tour").forEach(function (d) { var t = T[d.dataset.t], s = document.createElement("div"); s.innerHTML = head(t); d.querySelector("summary").innerHTML = s.firstChild.innerHTML; });
    document.querySelectorAll("[data-m]").forEach(function (e) { var a = 0, b = 0; D.w.forEach(function (w) { if (w.w.slice(0, 7) === e.dataset.m) w.t.forEach(function (t) { a += done(t); b += t.k.length; }); }); e.textContent = "⛪ " + a + " von " + b; });
    document.querySelectorAll("input[data-k]").forEach(function (c) { c.checked = !!st[c.dataset.k]; });
    $("k-zahl").textContent = n + " von " + D.k.length + " Kirchen"; $("k-balken").style.width = (n / D.k.length * 100) + "%"; sollText(n);
  }
  document.addEventListener("toggle", function (e) {
    var d = e.target; if (!d.matches || !d.matches("details.tour") || !d.open || d._ok) return;
    d._ok = 1; var t = T[d.dataset.t]; d.querySelector(".day-body").innerHTML = body(t); map(d.querySelector(".daymap"), t);
  }, true);
  document.addEventListener("change", function (e) {
    var k = e.target.dataset && e.target.dataset.k; if (!k) return;
    if (e.target.checked) st[k] = 1; else delete st[k]; save(); sync();
  });
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-all],[data-f]"); if (!b) return;
    if (b.dataset.all) { T[b.dataset.all].k.forEach(function (i) { st[id(D.k[i])] = 1; }); save(); sync(); return; }
    filter = b.dataset.f; document.querySelectorAll("[data-f]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); list();
  });
  $("k-suche").addEventListener("input", function () {
    var q = this.value.trim().toLowerCase(), o = $("k-treffer"); if (q.length < 3) { o.innerHTML = ""; return; }
    var r = []; T.forEach(function (t) { t.k.forEach(function (i) { if (D.k[i][0].toLowerCase().indexOf(q) >= 0) r.push('<li><a href="' + esc(gm(D.k[i])) + '" target="_blank" rel="noopener">' + esc(D.k[i][0]) + "</a>: " + t.tag + " " + day(t.d) + t.d.slice(0, 4) + ", " + esc(t.n) + "</li>"); }); });
    o.innerHTML = r.length ? "<ul>" + r.slice(0, 15).join("") + "</ul>" + (r.length > 15 ? '<p class="hint">und ' + (r.length - 15) + " weitere</p>" : "") : '<p class="hint">Nicht gefunden.</p>';
  });
  $("k-bonus").innerHTML = D.b.map(church).join("");
  stand(); list();
})();
