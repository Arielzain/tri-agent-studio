// Tri Agent Studio: the mobile menu and one image reveal. No tracking, no storage, no requests.
document.documentElement.classList.remove("no-js");
const btn = document.querySelector(".menu-btn"), menu = document.querySelector(".menu"), small = matchMedia("(max-width: 60rem)");
const rest = [document.querySelector("main"), document.querySelector(".foot")];
function set(open, byKey) {
  menu.classList.toggle("now", byKey);            // opened from the keyboard: no animation
  menu.classList.toggle("open", open);
  btn.setAttribute("aria-expanded", open);
  btn.textContent = open ? "Close" : "Menu";
  document.body.style.overflow = open ? "hidden" : "";
  rest.forEach(e => { e.inert = open; });
}
btn.addEventListener("click", e => set(btn.getAttribute("aria-expanded") !== "true", e.detail === 0));
addEventListener("keydown", e => { if (e.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { set(false, true); btn.focus(); } });
small.addEventListener("change", () => set(false, true));
addEventListener("pageshow", e => { if (e.persisted) set(false, true); });

// Pictures already on the first screen are never hidden; the others are uncovered once.
const pics = [...document.querySelectorAll(".reveal")].filter(p => p.getBoundingClientRect().top > innerHeight);
if ("IntersectionObserver" in window && pics.length) {
  // the tall top margin counts everything already scrolled past, so a jump down the page leaves nothing covered
  const seen = new IntersectionObserver(list => list.forEach(x => {
    if (x.isIntersecting) { x.target.classList.remove("wait"); seen.unobserve(x.target); }
  }), { rootMargin: "99999px 0px -60px 0px" });
  pics.forEach(p => { p.classList.add("wait"); seen.observe(p); });
}
