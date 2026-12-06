(function () {
  "use strict";
  var SUPPORTED = ["kk", "ru", "en"], KEY = "lang";

  function safeGet() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function safeSet(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* storage unavailable: ignore */ } }

  function initialLang() {
    var m = /[?&]lang=(kk|ru|en)\b/.exec(location.search);
    if (m) return m[1];
    var saved = safeGet();
    if (SUPPORTED.indexOf(saved) > -1) return saved;
    var nav = (navigator.language || "en").slice(0, 2).toLowerCase();
    return SUPPORTED.indexOf(nav) > -1 ? nav : "en";
  }

  function apply(lang) {
    var dict = window.I18N[lang];
    if (!dict) return;
    document.documentElement.setAttribute("lang", lang);
    document.title = dict.title;
    var meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute("content", dict.desc);
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      if (dict[k] === undefined) return;
      var i = el.hasAttribute("data-split") ? dict[k].indexOf(": ") : -1;
      if (i > 0) {
        el.textContent = "";
        var t = document.createElement("strong"); t.textContent = dict[k].slice(0, i);
        var d = document.createElement("span"); d.textContent = dict[k].slice(i + 2);
        el.appendChild(t); el.appendChild(d);
      } else { el.textContent = dict[k]; }
    });
    document.querySelectorAll("[data-i18n-alt]").forEach(function (el) {
      var k = el.getAttribute("data-i18n-alt");
      if (dict[k] !== undefined) el.setAttribute("alt", dict[k]);
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      var k = el.getAttribute("data-i18n-aria");
      if (dict[k] !== undefined) { el.setAttribute("aria-label", dict[k]); el.textContent = dict[k]; }
    });
    document.querySelectorAll(".langs button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang));
    });
    safeSet(lang);
  }

  document.querySelectorAll(".langs button").forEach(function (b) {
    b.addEventListener("click", function () { apply(b.getAttribute("data-lang")); });
  });

  var menuBtn = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", String(open));
  });
  nav.addEventListener("click", function (e) {
    if (e.target.tagName === "A") { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  });

  apply(initialLang());

  /* decorative extras: reveal on scroll + active nav link (page works without them) */
  document.documentElement.classList.add("js");
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
    var links = document.querySelectorAll("nav a");
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) links.forEach(function (a) {
          a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id);
        });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    document.querySelectorAll("main section").forEach(function (s) { so.observe(s); });
  } else { items.forEach(function (el) { el.classList.add("in"); }); }
})();
