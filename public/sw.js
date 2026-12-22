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
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("otobrain-") && k !== CACHE).map((k) => caches.delete(k))))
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

// Calendar reminders sent by the server (see Calendar settings).
self.addEventListener("push", (event) => {
  let data = {};
  try { data = event.data ? event.data.json() : {}; } catch { data = { title: "Otobrain reminder", body: event.data ? event.data.text() : "" }; }
  const title = data.title || "Otobrain reminder";
  event.waitUntil(
    self.registration.showNotification(title, {
      body: data.body || "",
      tag: data.tag || undefined,
      icon: "/icons/icon-192.png",
      badge: "/icons/icon-192.png",
      data: { url: data.url || "/calendar" },
    })
  );
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const url = new URL((event.notification.data && event.notification.data.url) || "/calendar", self.location.origin).href;
  event.waitUntil(
    self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((list) => {
      for (const c of list) if (c.url.startsWith(self.location.origin) && "navigate" in c) return c.navigate(url).then((w) => w && w.focus());
      return self.clients.openWindow(url);
    })
  );
});
