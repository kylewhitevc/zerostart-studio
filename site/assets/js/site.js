(function () {
  "use strict";

  var cfg = window.ZS || {};

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a") && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.textContent = "Menu";
      }
    });
  }

  document.querySelectorAll("[data-checkout]").forEach(function (link) {
    if (cfg.checkoutUrl) {
      link.setAttribute("href", cfg.checkoutUrl);
      link.removeAttribute("data-pending");
      return;
    }

    link.setAttribute("aria-disabled", "true");
    link.addEventListener("click", function (event) {
      event.preventDefault();
    });

    var note = document.createElement("span");
    note.className = "pending";
    note.textContent = "Checkout link pending";
    link.insertAdjacentElement("afterend", note);
  });

  document.querySelectorAll("[data-email]").forEach(function (link) {
    if (!cfg.email) {
      return;
    }

    if (link.tagName === "A") {
      link.setAttribute("href", "mailto:" + cfg.email);
    }

    link.textContent = cfg.email;
  });

  var reveals = document.querySelectorAll(".reveal");

  if (reveals.length && "IntersectionObserver" in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });

    reveals.forEach(function (node) {
      observer.observe(node);
    });
  } else {
    reveals.forEach(function (node) {
      node.classList.add("in");
    });
  }
})();
