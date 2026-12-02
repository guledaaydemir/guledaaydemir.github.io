/* KARM site: menu, reveal-on-scroll, hero slides, feature tabs, guide filters, checklists, language hint. */
(function () {
  "use strict";
  var d = document, reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (_) { return null; } }

  var burger = d.querySelector(".burger"), nav = d.getElementById("topnav");
  if (burger && nav) burger.addEventListener("click", function () {
    var open = burger.getAttribute("aria-expanded") !== "true";
    burger.setAttribute("aria-expanded", String(open)); nav.classList.toggle("open", open);
  });

  var rev = d.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("seen"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else rev.forEach(function (el) { el.classList.add("seen"); });

  var slides = d.querySelectorAll(".slides .slide");
  if (slides.length > 1) {
    var i = 0; slides[0].classList.add("on");
    if (!reduce) setInterval(function () { slides[i].classList.remove("on"); i = (i + 1) % slides.length; slides[i].classList.add("on"); }, 3800);
  }

  var tabs = d.querySelectorAll(".feat-tab");
  function selectTab(t) {
    tabs.forEach(function (x) {
      var on = x === t; x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1;
      d.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (t, n) {
    t.tabIndex = n === 0 ? 0 : -1;
    t.addEventListener("click", function () { selectTab(t); });
    t.addEventListener("keydown", function (ev) {
      var k = ev.key, j = n;
      if (k === "ArrowDown" || k === "ArrowRight") j = (n + 1) % tabs.length;
      else if (k === "ArrowUp" || k === "ArrowLeft") j = (n - 1 + tabs.length) % tabs.length;
      else return;
      ev.preventDefault(); selectTab(tabs[j]); tabs[j].focus();
    });
  });

  var filters = d.querySelectorAll(".filters button");
  filters.forEach(function (b) {
    b.addEventListener("click", function () {
      var c = b.dataset.cat;
      filters.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      d.querySelectorAll(".gcards .gcard").forEach(function (g) { g.hidden = !(c === "all" || g.dataset.cat === c); });
    });
  });

  d.querySelectorAll(".checklist input[data-key]").forEach(function (cb) {
    var k = "karm-check-" + cb.dataset.key;
    cb.checked = store(k) === "1";
    cb.addEventListener("change", function () { store(k, cb.checked ? "1" : "0"); });
  });

  var hint = d.querySelector(".lang-hint");
  if (hint && !store("karm-hint")) {
    var langs = (navigator.languages || [navigator.language || ""]).map(function (l) { return l.slice(0, 2).toLowerCase(); });
    var here = d.documentElement.lang, link = null;
    if (langs[0] !== here) hint.querySelectorAll("a[data-lang]").forEach(function (a) { if (!link && langs[0] === a.dataset.lang) link = a; });
    if (link) {
      link.hidden = false;
      setTimeout(function () { hint.classList.add("show"); }, 1200);
      hint.querySelector("button").addEventListener("click", function () { hint.classList.remove("show"); store("karm-hint", "1"); });
    }
  }
})();
