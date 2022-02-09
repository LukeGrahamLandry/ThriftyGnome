async function recordPageView(event) {
    let data = await event.request.json();
    data.ip = event.request.headers.get("CF-Connecting-IP")
    console.log(data.ip, data.page, data.referrer)
}

addEventListener("fetch", event => {
    if (event.request.method === "POST") {
        recordPageView(event);
    }
});

