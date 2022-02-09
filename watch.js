! function() {
    let data = {
        page: window.location.pathname,
        referrer: window.document.referrer
    }
    let encoded = JSON.stringify(data);

    let target = "/api/analytics";
    let request = new XMLHttpRequest();
    request.open("POST", target, true);
    request.setRequestHeader("Content-Type", "application/json");
    request.send(encoded);
}();