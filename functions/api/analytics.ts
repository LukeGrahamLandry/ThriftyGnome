async function recordPageView(request) {
    let data = await request.json();
    data.ip = request.headers.get("CF-Connecting-IP")
    console.log(data.ip, data.page, data.referrer)
}

export async function onRequestPost(request) {
  recordPageView(request);
  return new Response(`Hello world`);
}
