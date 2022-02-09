! function() {
    let data = {
        page: window.location.pathname,
        referrer: window.document.referrer
    }
    let encoded = JSON.stringify(data);

    let target = "/analytics";
    let request = new XMLHttpRequest();
    request.open("POST", target, true);
    n.setRequestHeader("Content-Type", "application/json");
    n.setRequestHeader("Accept", "application/json");
    n.send(encoded);
}();