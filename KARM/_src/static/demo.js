/* KARM demo: a tiny browser ritual with the 22 Major Arcana (1909 art). Intention -> shuffle -> fan -> revelation. */
(function () {
  "use strict";
  var root = document.getElementById("demo"), raw = document.getElementById("demo-data");
  if (!root || !raw) return;
  var D = JSON.parse(raw.textContent), ids = Object.keys(D.cards).sort();
  var EL = { fire: "#ff8a3d", water: "#5aa8ff", air: "#cfe6ff", earth: "#7fd37a" };
  var reversals = true, intent = 0;
  function h(tag, attrs, html) {
    var el = document.createElement(tag);
    for (var k in attrs || {}) el.setAttribute(k, attrs[k]);
    if (html !== undefined) el.innerHTML = html;
    return el;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function rand(n) { // unbiased, like the app's crypto Fisher-Yates
    var c = window.crypto || window.msCrypto;
    if (!c) return Math.floor(Math.random() * n);
    var lim = Math.floor(4294967296 / n) * n, b = new Uint32Array(1);
    do { c.getRandomValues(b); } while (b[0] >= lim);
    return b[0] % n;
  }
  function shuffled() { var a = ids.slice(); for (var i = a.length - 1; i > 0; i--) { var j = rand(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  var stage = h("div", { "class": "d-stage" });
  root.innerHTML = ""; root.appendChild(stage);

  function start() {
    stage.innerHTML = "";
    stage.appendChild(h("p", { "class": "d-ask" }, esc(D.ask)));
    var chips = h("div", { "class": "d-chips", role: "group" });
    D.intentions.forEach(function (t, i) {
      var b = h("button", { type: "button", "aria-pressed": String(i === intent) }, esc(t));
      b.addEventListener("click", function () { intent = i; chips.querySelectorAll("button").forEach(function (x, j) { x.setAttribute("aria-pressed", String(j === i)); }); });
      chips.appendChild(b);
    });
    stage.appendChild(chips);
    var deck = h("div", { "class": "d-deck", "aria-hidden": "true" });
    for (var i = 0; i < 12; i++) {
      var c = h("i", { "class": "dc" });
      c.style.transform = "translate(" + (-i * .6) + "px," + (-i * .8) + "px)";
      c.style.setProperty("--a", (i * 30) + "deg");
      c.style.setProperty("--x", (-i * .6) + "px"); c.style.setProperty("--y", (-i * .8) + "px"); c.style.setProperty("--r", ((i % 3) - 1) + "deg");
      c.style.animationDelay = (i * 0.04) + "s";
      deck.appendChild(c);
    }
    stage.appendChild(deck);
    var lab = h("label", { "class": "d-toggle" });
    var cb = h("input", { type: "checkbox" }); cb.checked = reversals;
    cb.addEventListener("change", function () { reversals = cb.checked; });
    lab.appendChild(cb); lab.appendChild(document.createTextNode(D.reversals));
    stage.appendChild(lab);
    var go = h("button", { type: "button", "class": "btn" }, esc(D.shuffle));
    go.addEventListener("click", function () {
      go.disabled = true; chips.remove(); lab.remove();
      stage.querySelector(".d-ask").textContent = D.shuffling;
      deck.classList.add("shuffling");
      setTimeout(fan, 1900);
    });
    stage.appendChild(go);
  }

  function fan() {
    var order = shuffled();
    stage.innerHTML = "";
    stage.appendChild(h("p", { "class": "d-status", "aria-live": "polite" }, esc(D.choose)));
    var f = h("div", { "class": "d-fan", role: "group", "aria-label": D.choose });
    var n = order.length, spread = window.innerWidth < 700 ? 64 : 80;
    order.forEach(function (id, i) {
      var b = h("button", { type: "button", "class": "fc", "aria-label": D.major + " " + (i + 1) });
      b.style.setProperty("--rot", (-spread / 2 + spread * i / (n - 1)) + "deg");
      b.style.transitionDelay = (i * 0.025) + "s";
      b.addEventListener("click", function () {
        f.querySelectorAll(".fc").forEach(function (x) { if (x !== b) x.classList.add("gone"); });
        var rev = reversals && rand(2) === 1;
        setTimeout(function () { reveal(id, rev); }, 550);
      });
      f.appendChild(b);
    });
    stage.appendChild(f);
    requestAnimationFrame(function () { requestAnimationFrame(function () { f.classList.add("dealt"); }); });
  }

  function reveal(id, rev) {
    var c = D.cards[id];
    stage.innerHTML = "";
    var wrap = h("div", { "class": "d-reveal" });
    var card = h("div", { "class": "d-card" + (rev ? " rev" : "") });
    card.style.setProperty("--el", EL[c.element] || "#e8c88f");
    card.innerHTML = '<span class="circle"></span><span class="burst"></span><div class="in"><div class="b"></div><div class="f" role="img" aria-label="' + esc(c.name) + '"></div></div>';
    card.querySelector(".f").style.backgroundImage = "url(" + D.img + id + "-600.webp)";
    var kw = (rev ? c.rev : c.up).map(function (k) { return "<li>" + esc(k) + "</li>"; }).join("");
    var text = h("div", { "class": "d-text", "aria-live": "polite" },
      '<span class="rn">' + esc(c.roman) + " · " + esc(D.major) + " · " + esc(D.elements[c.element] || "") + "</span>" +
      "<h3>" + esc(c.name) + "</h3>" +
      '<p class="arch">' + esc(c.archetype) + " — " + esc(rev ? D.reversed : D.upright) + "</p>" +
      '<p class="lbl">' + esc(D.keywords) + '</p><ul class="kw">' + kw + "</ul>" +
      '<p class="lbl">' + esc(D.today) + "</p><p>" + esc(rev ? c.daily_rev : c.daily) + "</p>" +
      '<p class="lbl">' + esc(D.reflect) + '</p><p class="q">' + esc(c.q) + "</p>");
    var act = h("div", { "class": "d-actions" });
    var again = h("button", { type: "button", "class": "btn ghost" }, esc(D.again));
    again.addEventListener("click", start);
    var get = h("a", { "class": "btn", href: D.storeUrl }, esc(D.get));
    act.appendChild(get); act.appendChild(again);
    text.appendChild(act);
    wrap.appendChild(card); wrap.appendChild(text);
    stage.appendChild(wrap);
  }
  start();
})();

/* KARM card explorer: pick any Major Arcana and read it upright or reversed. The first card is rendered by build.py. */
(function () {
  "use strict";
  var root = document.getElementById("xp"), raw = document.getElementById("demo-data");
  if (!root || !raw) return;
  var D = JSON.parse(raw.textContent);
  var detail = root.querySelector(".xp-detail"), card = root.querySelector(".xp-card"), inner = card.querySelector(".in");
  var img = card.querySelector("img"), txt = root.querySelector(".xp-text");
  var picks = root.querySelectorAll(".xp-pick"), seg = root.querySelectorAll(".xp-seg button");
  var cur = root.querySelector('.xp-pick[aria-pressed="true"]').getAttribute("data-id"), rev = false;
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function render() {
    var c = D.cards[cur];
    txt.querySelector(".rn").textContent = c.roman + " · " + D.major + " · " + (D.elements[c.element] || "");
    txt.querySelector("h3").textContent = c.name;
    txt.querySelector(".arch").textContent = c.archetype;
    txt.querySelector(".kw").innerHTML = (rev ? c.rev : c.up).map(function (k) { return "<li>" + esc(k) + "</li>"; }).join("");
    txt.querySelector(".xp-daily").textContent = rev ? c.daily_rev : c.daily;
    txt.querySelector(".q").textContent = c.q;
    card.classList.toggle("rev", rev);
    seg.forEach(function (b) { b.setAttribute("aria-pressed", String((b.getAttribute("data-o") === "rev") === rev)); });
  }
  picks.forEach(function (b) {
    b.addEventListener("click", function () {
      var id = b.getAttribute("data-id");
      if (id === cur) return;
      cur = id;
      picks.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      img.src = D.img + id + "-600.webp"; img.alt = D.cards[id].name;
      inner.classList.remove("swap"); void inner.offsetWidth; inner.classList.add("swap");
      render();
      if (window.innerWidth < 1000) {
        var r = detail.getBoundingClientRect();
        if (r.top < 70 || r.bottom > window.innerHeight) detail.scrollIntoView({ block: "nearest", behavior: "smooth" });
      }
    });
  });
  seg.forEach(function (b) {
    b.addEventListener("click", function () { rev = b.getAttribute("data-o") === "rev"; render(); });
  });
})();
