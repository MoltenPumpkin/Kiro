// api(): every request to the API goes through here (assignment 60).
//
//   const metrics = await api("GET", "/api/metrics");
//   const answer = await api("POST", "/api/log", { metric, date, mode, value });
//
// Sends the X-Kiro header, sends and reads JSON, and throws an Error with
// the server's message when the answer is a failure.

export async function api(method, url, body) {
    const options = { method, headers: { "X-Kiro": "1" } };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }
    const response = await fetch(url, options);
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.error || `Request failed (${response.status})`);
    }
    return data;
}
