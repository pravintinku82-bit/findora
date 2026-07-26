/* ================================================================
   FINDORA — main.js
   Loading screen, dark mode toggle, scroll reveal animations,
   toast notifications, and small UI interactions.
   ================================================================ */

document.addEventListener("DOMContentLoaded", () => {
  /* ---------- Loading Screen ---------- */
  const loader = document.getElementById("loading-screen");
  if (loader) {
    window.addEventListener("load", () => {
      setTimeout(() => loader.classList.add("hide"), 350);
    });
    // Fallback in case 'load' already fired
    setTimeout(() => loader.classList.add("hide"), 1500);
  }

  /* ---------- Dark Mode Toggle ---------- */
  const themeToggle = document.getElementById("theme-toggle");
  const root = document.documentElement;
  const savedTheme = getCookie("findora_theme") || "light";
  if (savedTheme === "dark") root.setAttribute("data-theme", "dark");
  updateThemeIcon();

  if (themeToggle) {
    themeToggle.addEventListener("click", () => {
      const isDark = root.getAttribute("data-theme") === "dark";
      if (isDark) {
        root.removeAttribute("data-theme");
        setCookie("findora_theme", "light", 365);
      } else {
        root.setAttribute("data-theme", "dark");
        setCookie("findora_theme", "dark", 365);
      }
      updateThemeIcon();
    });
  }

  function updateThemeIcon() {
    if (!themeToggle) return;
    const isDark = root.getAttribute("data-theme") === "dark";
    themeToggle.innerHTML = isDark
      ? '<i class="fa-solid fa-sun"></i>'
      : '<i class="fa-solid fa-moon"></i>';
  }

  /* ---------- Scroll Reveal ---------- */
  const revealEls = document.querySelectorAll(".reveal");
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("active");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );
  revealEls.forEach((el) => observer.observe(el));

  /* ---------- Auto-dismiss Bootstrap Toasts ---------- */
  document.querySelectorAll(".toast").forEach((toastEl) => {
    const toast = new bootstrap.Toast(toastEl, { delay: 4000 });
    toast.show();
  });

  /* ---------- Star Rating Live Preview (Add Review Form) ---------- */
  const starLabels = document.querySelectorAll(".star-rating-input label");
  starLabels.forEach((label) => {
    label.addEventListener("mouseenter", () => {
      document.getElementById("rating-hint") &&
        (document.getElementById("rating-hint").textContent = label.dataset.value + " star(s)");
    });
  });

  /* ---------- Navbar shrink on scroll ---------- */
  const navbar = document.querySelector(".navbar-findora");
  if (navbar) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 40) navbar.classList.add("shadow-sm");
      else navbar.classList.remove("shadow-sm");
    });
  }
});

/* ---------- Cookie helpers (used for theme persistence) ---------- */
function setCookie(name, value, days) {
  const d = new Date();
  d.setTime(d.getTime() + days * 24 * 60 * 60 * 1000);
  document.cookie = `${name}=${value};expires=${d.toUTCString()};path=/`;
}
function getCookie(name) {
  const match = document.cookie.match(new RegExp("(^| )" + name + "=([^;]+)"));
  return match ? match[2] : null;
}

/* ---------- Business Search Autocomplete-ish helper ---------- */
function clearSearchFilters() {
  document.querySelectorAll(".search-glass input, .search-glass select").forEach((el) => {
    el.value = "";
  });
}
