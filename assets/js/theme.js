// The header's light/dark toggle. The page starts on the system's choice;
// a click stores the visitor's own, which the inline script in <head> reads.
(function () {
  var btn = document.querySelector(".theme-toggle");
  if (!btn) return;
  function current() {
    var t = document.documentElement.dataset.theme;
    if (t) return t;
    return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function label() {
    btn.setAttribute("aria-pressed", current() === "dark" ? "true" : "false");
  }
  btn.addEventListener("click", function () {
    var next = current() === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
    label();
  });
  label();
})();
