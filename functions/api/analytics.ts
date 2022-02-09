async function recordPageView(event) {
    let data = await event.request.json();
    data.ip = event.request.headers.get("CF-Connecting-IP")
    console.log(data.ip, data.page, data.referrer)
}

addEventListener("fetch", event => {
    if (event.request.method.toUpperCase() === "POST") {
        recordPageView(event);
        event.respondWith();
        return new Response(`page view recorded`, {
            status: 200,
            headers: {
              'Allow': 'GET, POST'
            }
          })
    } else {
        return new Response(`only post requests are recorded`, {
            status: 200,
            headers: {
              'Allow': 'GET, POST'
            }
          });
    }

    
});

