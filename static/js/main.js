/* =====================================================================
   Quill — main.js
   Vanilla JavaScript only, zero libraries. Every init is guard-claused.
   ===================================================================== */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Mobile navigation ---------- */
  function initMobileNav() {
    var toggle = document.getElementById("navToggle");
    var nav = document.getElementById("navPrimary");
    if (!toggle || !nav) return;

    function close() {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Open menu");
    }
    function open() {
      nav.classList.add("is-open");
      toggle.setAttribute("aria-expanded", "true");
      toggle.setAttribute("aria-label", "Close menu");
    }

    toggle.addEventListener("click", function () {
      if (nav.classList.contains("is-open")) close();
      else open();
    });

    // Close when a link is tapped (mobile) or Escape pressed.
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        if (window.matchMedia("(max-width: 860px)").matches) close();
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        close();
        toggle.focus();
      }
    });
  }

  /* ---------- Sticky-header hairline on scroll ---------- */
  function initHeaderShadow() {
    var header = document.getElementById("siteHeader");
    if (!header) return;
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Scroll reveal (IntersectionObserver) ---------- */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    if (!items.length) return;

    if (reduceMotion || !("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });

    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Newsletter validation ---------- */
  function initNewsletter() {
    var form = document.getElementById("subForm");
    if (!form) return;
    var input = document.getElementById("subEmail");
    var msg = document.getElementById("subMsg");
    var re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!input || !msg) return;
      var val = input.value.trim();
      if (!re.test(val)) {
        msg.textContent = "Please enter a valid email address.";
        msg.className = "form-msg err";
        input.focus();
        return;
      }
      msg.textContent = "Thank you — check your inbox to confirm. See you in a fortnight.";
      msg.className = "form-msg ok";
      form.reset();
    });

    input && input.addEventListener("input", function () {
      if (msg && msg.classList.contains("err")) {
        msg.textContent = "";
        msg.className = "form-msg";
      }
    });
  }

  /* ---------- Back-to-top floating button ---------- */
  function initBackToTop() {
    var btn = document.getElementById("toTop");
    if (!btn) return;
    var onScroll = function () {
      var show = window.scrollY > 640;
      btn.classList.toggle("show", show);
      if (show) btn.removeAttribute("hidden");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
    });
  }

  /* ---------- Reading progress bar (post page) ---------- */
  function initReadingProgress() {
    var bar = document.getElementById("readProgress");
    var article = document.querySelector("article");
    if (!bar || !article) return;

    var update = function () {
      var rect = article.getBoundingClientRect();
      var total = rect.height - window.innerHeight;
      var scrolled = -rect.top;
      var pct = total > 0 ? Math.min(1, Math.max(0, scrolled / total)) : 0;
      bar.style.width = (pct * 100).toFixed(1) + "%";
    };
    update();
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
  }

  /* ---------- Footnotes: smooth scroll + focus target ---------- */
  function initFootnotes() {
    var refs = document.querySelectorAll(".fn-ref, .fn-back");
    if (!refs.length) return;
    refs.forEach(function (link) {
      link.addEventListener("click", function (e) {
        var id = link.getAttribute("href");
        if (!id || id.charAt(0) !== "#") return;
        var target = document.getElementById(id.slice(1));
        if (!target) return;
        e.preventDefault();
        target.scrollIntoView({
          behavior: reduceMotion ? "auto" : "smooth",
          block: "center"
        });
        // Move focus for screen-reader users without a visible jump.
        target.setAttribute("tabindex", "-1");
        target.focus({ preventScroll: true });
      });
    });
  }

  /* ---------- Boot ---------- */
  function boot() {
    initMobileNav();
    initHeaderShadow();
    initReveal();
    initNewsletter();
    initBackToTop();
    initReadingProgress();
    initFootnotes();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
