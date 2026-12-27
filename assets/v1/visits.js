// Visit counts (Umami, cookieless, stack piccolo-umami) for pages without the
// sites bar, such as /play/'s core pages: <script src=".../visits.js"></script>.
// The same loader as the top of sites-header.html (keep the two the same).
(function () {
  var host = location.hostname;
  if (host !== "get-piccolo.app" && !/\.get-piccolo\.app$/.test(host)) return;
  if (/^\/(pair|join)(\/|$)/.test(location.pathname)) return;
  var script = document.createElement("script");
  script.defer = true;
  script.src = "https://get-piccolo.app/u/script.js";
  script.setAttribute("data-website-id", "0de902fa-a917-47bd-a8df-c0f36bfa52d2");
  script.setAttribute("data-host-url", "https://get-piccolo.app/u");
  document.head.appendChild(script);
})();
