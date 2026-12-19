
const CACHE_NAME = "heartspace-static-v3";

const STATIC_FILES = [
    "/static/css/style.css",
    "/static/offline.html"
];

// Install and cache essential files
self.addEventListener("install", (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            return cache.addAll(STATIC_FILES);
        })
    );

    self.skipWaiting();
});

// Activate the latest service worker
self.addEventListener("activate", (event) => {
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames
                    .filter((name) => name !== CACHE_NAME)
                    .map((name) => caches.delete(name))
            );
        })
    );

    self.clients.claim();
});

// Handle requests
self.addEventListener("fetch", (event) => {
    const request = event.request;
    const url = new URL(request.url);

    if (
        request.method !== "GET" ||
        url.origin !== self.location.origin
    ) {
        return;
    }

    // Show offline page when a website page cannot load
    if (request.mode === "navigate") {
        event.respondWith(
            (async () => {
                try {
                    return await fetch(request, { cache: "no-store" });
                } catch (error) {
                    const offlinePage = await caches.match(
                        "/static/offline.html"
                    );

                    return offlinePage || new Response(
                        "You are offline. Please check your connection.",
                        {
                            status: 503,
                            headers: {
                                "Content-Type": "text/plain; charset=utf-8"
                            }
                        }
                    );
                }
            })()
        );

        return;
    }

    // Use cached static files when offline
    if (url.pathname.startsWith("/static/")) {
        event.respondWith(
            (async () => {
                try {
                    return await fetch(request);
                } catch (error) {
                    return await caches.match(request) || Response.error();
                }
            })()
        );
    }
});
