// Light and dark. Loaded in <head>, before the page draws, so it never flashes the wrong mode.
// With no saved choice the page follows the system and keeps following it; a click saves a choice.
(function () {
  var KEY = "dhondooo-mode", root = document.documentElement, saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  if (saved !== "light" && saved !== "dark") saved = null;
  var query = window.matchMedia("(prefers-color-scheme: dark)");
  function system() { return query.matches ? "dark" : "light"; }
  function apply(mode) {
    root.setAttribute("data-mode", mode);
    var follow = document.querySelectorAll("[data-follow]");
    for (var i = 0; i < follow.length; i++) follow[i].setAttribute("data-m", mode);
    var b = document.getElementById("mode");
    if (b) {
      b.setAttribute("aria-pressed", String(mode === "dark"));
      b.setAttribute("aria-label", mode === "dark" ? "Switch to light mode" : "Switch to dark mode");
    }
  }
  apply(saved || system());
  query.addEventListener("change", function () { if (!saved) apply(system()); });
  document.addEventListener("DOMContentLoaded", function () {
    apply(root.getAttribute("data-mode"));
    var b = document.getElementById("mode");
    if (!b) return;
    b.addEventListener("click", function () {
      saved = root.getAttribute("data-mode") === "dark" ? "light" : "dark";
      try { localStorage.setItem(KEY, saved); } catch (e) {}
      apply(saved);
    });
  });
})();
