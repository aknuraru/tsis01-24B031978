/*
 * Page behaviour: profile fields, mobile menu (FR-10),
 * scroll reveal (respects reduced motion), active nav link, footer year.
 */
(function () {
  "use strict";

  var root = document.documentElement;
  root.classList.add("js");

  function fillProfile() {
    var p = window.PROFILE || {};
    var nodes = document.querySelectorAll("[data-profile]");
    for (var i = 0; i < nodes.length; i++) {
      var key = nodes[i].getAttribute("data-profile");
      if (typeof p[key] === "string") nodes[i].textContent = p[key];
    }
  }

  function initMenu() {
    var button = document.querySelector('[data-testid="menu"]');
    var nav = document.getElementById("site-nav");
    if (!button || !nav) return;

    function setOpen(open) {
      button.setAttribute("aria-expanded", open ? "true" : "false");
      nav.classList.toggle("is-open", open);
      var dict = (window.CONTENT || {})[root.lang] || {};
      var label = open ? dict["menu.close"] : dict["menu.open"];
      if (label) button.setAttribute("aria-label", label);
    }

    button.addEventListener("click", function () {
      setOpen(button.getAttribute("aria-expanded") !== "true");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        button.focus();
      }
    });
    document.addEventListener("languagechange", function () {
      setOpen(button.getAttribute("aria-expanded") === "true");
    });
  }

  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) {
      for (var i = 0; i < items.length; i++) items[i].classList.add("is-visible");
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    for (var j = 0; j < items.length; j++) io.observe(items[j]);
  }

  function initActiveNav() {
    var links = document.querySelectorAll('#site-nav a[href^="#"]');
    if (!links.length || !("IntersectionObserver" in window)) return;
    var map = {};
    for (var i = 0; i < links.length; i++) map[links[i].getAttribute("href").slice(1)] = links[i];
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var link = map[entry.target.id];
        if (!link || !entry.isIntersecting) return;
        for (var k = 0; k < links.length; k++) links[k].removeAttribute("aria-current");
        link.setAttribute("aria-current", "location");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(map).forEach(function (id) {
      var section = document.getElementById(id);
      if (section) io.observe(section);
    });
  }

  function initYear() {
    var nodes = document.querySelectorAll("[data-year]");
    for (var i = 0; i < nodes.length; i++) nodes[i].textContent = String(new Date().getFullYear());
  }

  function init() {
    fillProfile();
    initMenu();
    initReveal();
    initActiveNav();
    initYear();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
