// Otobrain offline helper.
// Consult guides you open are kept on this device so they still load when
// hospital Wi-Fi drops. Everything else always comes from the network.
// Signing out clears the saved copies.
const CACHE = "otobrain-guides-v1";
const OFFLINE = "/offline.html";

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((c) => c.add(OFFLINE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET" || req.mode !== "navigate") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Leaving the site's signed-in area: forget saved pages.
  if (url.pathname.startsWith("/login")) {
    event.waitUntil(caches.delete(CACHE));
    return;
  }

  const isGuide = url.pathname.startsWith("/consult-guides/");
  event.respondWith(
    fetch(req)
      .then((res) => {
        if (isGuide && res.ok && !res.redirected) {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      })
      .catch(async () => (await caches.match(req)) || (await caches.match(OFFLINE)) || Response.error())
  );
});
