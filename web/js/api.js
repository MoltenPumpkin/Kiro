/*
===============================================================================
 web/js/api.js  -  talking to the Python backend
===============================================================================

 Every request to the backend goes through api() below. It sends and reads
 JSON, adds the "X-Kiro: 1" header the backend requires for changes (other
 websites can't add it, which keeps them from touching your data), and turns
 error answers into thrown Errors carrying the backend's message.

 The routes themselves are listed at the top of backend/api.py.
===============================================================================
*/

/**
 * Call the backend. `body` (optional) is sent as JSON; the JSON answer is
 * returned. Throws an Error with the server's message if it says no.
 */
export async function api(method, url, body) {
    const options = { method, headers: { "X-Kiro": "1" } };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }
    const response = await fetch(url, options);
    if (!response.ok) {
        throw new Error((await response.text()) || `Request failed (${response.status})`);
    }
    return response.json();
}

/** Build "url?key=value&..." from an object, skipping empty values. */
export function withQuery(url, params) {
    const query = new URLSearchParams();
    for (const [key, value] of Object.entries(params)) {
        if (value !== undefined && value !== null && value !== "") {
            query.set(key, value);
        }
    }
    const text = query.toString();
    return text ? `${url}?${text}` : url;
}

/**
 * Send a file to be previewed for import. The file goes as the request
 * body itself (no form encoding), with its name in a header.
 */
export async function uploadForPreview(file) {
    const response = await fetch("/api/import/preview", {
        method: "POST",
        headers: { "X-Kiro": "1", "X-Filename": encodeURIComponent(file.name) },
        body: file,
    });
    if (!response.ok) {
        throw new Error(await response.text());
    }
    return response.json();
}
