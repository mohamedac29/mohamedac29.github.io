/* Small, dependency-free enhancements. Everything degrades gracefully. */
(function () {
  "use strict";

  // Mobile navigation -------------------------------------------------------
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });

    // Close after choosing a destination, or on Escape.
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  // Scroll reveal -----------------------------------------------------------
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var items = document.querySelectorAll(".reveal");

  if (!reduced && "IntersectionObserver" in window && items.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }
    );
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  // Abstract toggles ---------------------------------------------------------
  document.querySelectorAll("[data-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = document.getElementById(btn.getAttribute("data-toggle"));
      if (!target) return;
      var open = target.hasAttribute("hidden");
      if (open) {
        target.removeAttribute("hidden");
      } else {
        target.setAttribute("hidden", "");
      }
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      var label = btn.querySelector("span");
      if (label) label.textContent = open ? "Hide abstract" : "Abstract";
    });
  });

  // Copy BibTeX --------------------------------------------------------------
  document.querySelectorAll("[data-bib]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      // newlines are stored escaped so the attribute stays on one line
      var text = btn.getAttribute("data-bib").replace(/\\n/g, "\n");
      var done = function () {
        var label = btn.querySelector("span");
        var original = label ? label.textContent : btn.textContent;
        if (label) label.textContent = "Copied";
        btn.classList.add("copied");
        window.setTimeout(function () {
          if (label) label.textContent = original;
          btn.classList.remove("copied");
        }, 1600);
      };

      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () {});
      } else {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); done(); } catch (err) {}
        document.body.removeChild(ta);
      }
    });
  });

  // Publication year filter -------------------------------------------------
  var filters = document.querySelectorAll(".filter[data-filter]");
  var papers = document.querySelectorAll(".papers [data-pub-year]");
  var empty = document.querySelector(".papers__empty");

  if (filters.length && papers.length) {
    filters.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var want = btn.getAttribute("data-filter");
        var shown = 0;

        filters.forEach(function (b) {
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });

        papers.forEach(function (card) {
          var show = want === "all" || card.getAttribute("data-pub-year") === want;
          card.classList.toggle("is-hidden", !show);
          if (show) shown++;
        });

        if (empty) empty.hidden = shown !== 0;
      });
    });
  }

  // Older news ---------------------------------------------------------------
  var more = document.querySelector("[data-news-more]");
  if (more) {
    more.addEventListener("click", function () {
      document.querySelectorAll(".news__item.is-hidden").forEach(function (el) {
        el.classList.remove("is-hidden");
      });
      more.remove();
    });
  }

  // Footer year --------------------------------------------------------------
  var yearEls = document.querySelectorAll(".footer__legal [data-year]");
  var year = String(new Date().getFullYear());
  yearEls.forEach(function (el) { el.textContent = year; });
})();
