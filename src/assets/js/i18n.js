/*
 * Language switching (FR-01, FR-09).
 * Order: ?lang= parameter -> saved choice -> browser language -> "en".
 * Text is set with textContent only (no innerHTML) to avoid XSS.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "site-lang";
  var DEFAULT_LANG = "en";
  var LANGS = window.LANGS || ["kk", "ru", "en"];
  var CONTENT = window.CONTENT || {};
  var PROFILE = window.PROFILE || { name: "" };

  function isSupported(code) {
    return LANGS.indexOf(code) !== -1 && !!CONTENT[code];
  }

  function readSaved() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null; // storage blocked (private mode, strict settings)
    }
  }

  function save(code) {
    try {
      window.localStorage.setItem(STORAGE_KEY, code);
    } catch (e) {
      /* ignore: the site still works without persistence */
    }
  }

  function pickLanguage() {
    var fromUrl = null;
    try {
      fromUrl = new URLSearchParams(window.location.search).get("lang");
    } catch (e) {
      fromUrl = null;
    }
    if (fromUrl && isSupported(fromUrl)) return fromUrl;

    var saved = readSaved();
    if (saved && isSupported(saved)) return saved;

    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    if (browser === "kk" || browser === "ru") return browser;

    return DEFAULT_LANG;
  }

  function t(dict, key) {
    var value = dict[key];
    if (typeof value !== "string") value = CONTENT[DEFAULT_LANG][key];
    if (typeof value !== "string") return null;
    return value.replace(/\{name\}/g, function () { return PROFILE.name; });
  }

  function render(code) {
    var dict = CONTENT[code];
    var root = document.documentElement;
    root.lang = code;

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var text = t(dict, nodes[i].getAttribute("data-i18n"));
      if (text !== null) nodes[i].textContent = text;
    }

    // data-i18n-attr="aria-label:menu.open; title:footer.top"
    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute("data-i18n-attr").split(";");
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(":");
        if (parts.length !== 2) continue;
        var val = t(dict, parts[1].trim());
        if (val !== null) attrNodes[j].setAttribute(parts[0].trim(), val);
      }
    }

    var titleKey = root.getAttribute("data-title-key") || "meta.title";
    var descKey = root.getAttribute("data-desc-key") || "meta.description";
    var title = t(dict, titleKey);
    if (title) document.title = title;
    var desc = document.querySelector('meta[name="description"]');
    var d = t(dict, descKey);
    if (desc && d) desc.setAttribute("content", d);

    var buttons = document.querySelectorAll("[data-lang]");
    for (var b = 0; b < buttons.length; b++) {
      var active = buttons[b].getAttribute("data-lang") === code;
      buttons[b].setAttribute("aria-pressed", active ? "true" : "false");
    }

    // Keep internal links in the chosen language (also for "open in new tab").
    var keep = document.querySelectorAll("a[data-keep-lang]");
    for (var n = 0; n < keep.length; n++) {
      var base = keep[n].getAttribute("data-href") || keep[n].getAttribute("href");
      keep[n].setAttribute("data-href", base);
      try {
        var url = new URL(base, window.location.href);
        url.searchParams.set("lang", code);
        keep[n].setAttribute("href", url.pathname + url.search + url.hash);
      } catch (e) { /* leave link unchanged */ }
    }

    document.dispatchEvent(new CustomEvent("languagechange", { detail: { lang: code } }));
  }

  function updateUrl(code) {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set("lang", code);
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) {
      /* old browser or file:// restrictions: skip */
    }
  }

  function setLanguage(code) {
    if (!isSupported(code)) code = DEFAULT_LANG;
    render(code);
    save(code);
    updateUrl(code);
  }

  function init() {
    var buttons = document.querySelectorAll("[data-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function (event) {
        setLanguage(event.currentTarget.getAttribute("data-lang"));
      });
    }
    render(pickLanguage());
  }

  window.SiteI18n = { setLanguage: setLanguage, pickLanguage: pickLanguage };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
