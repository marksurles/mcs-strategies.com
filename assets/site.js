// Sound follows the visitor's computer: the site never holds a video on mute.
// Videos with sound don't autoplay, so pressing play gives sound at the system volume.
// Browsers autoplay only muted video, so silent loops start muted; the first touch or key
// press anywhere clears that flag, which they allow during a user gesture.
(function () {
  function unmute() {
    document.querySelectorAll("video").forEach(function (v) { v.muted = false; });
  }
  ["pointerdown", "keydown"].forEach(function (e) {
    document.addEventListener(e, unmute, { once: true, capture: true });
  });
})();
// The home tiles loop without controls, so visitors who ask for less motion get the still posters.
if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
  document.querySelectorAll(".tech video, .hero-herd video").forEach(function (v) { v.removeAttribute("autoplay"); v.pause(); });
}
