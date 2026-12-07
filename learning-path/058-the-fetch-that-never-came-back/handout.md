# 058 · The Fetch That Never Came Back

**Unit 6: Browser foundations** · Assignment 58 of 100 · Type: **Debug** (3 bugs) · Time: about 60 minutes

## Mission

The weather widget asks the server for a city's weather and shows it. Or
it's meant to. Type "Oslo" and it says `undefined: undefined°C,
undefined`. Type a city the server doesn't know and it cheerfully shows the
same nonsense instead of an error. Find the **3** bugs.

## What you'll learn

- `fetch`: asking a server for data from the page.
- **Promises** and `async` / `await`.
- Why `fetch` doesn't throw for a 404, and checking `response.ok`.
- Reading the browser's developer tools: the Console and Network tabs.

## Why it matters

Every bit of data on Kiro's pages arrives through `api()` in
`web/js/api.js`: it `await`s `fetch`, checks `response.ok`, and throws an
`Error` with the server's message when the answer is a failure. All three of
today's bugs are mistakes that `api()` was written to avoid.

## The concept

Asking a server takes time, so `fetch` doesn't return the answer: it returns
a **promise**, a placeholder for an answer that arrives later. Inside an
`async` function, `await` pauses until the promise has its value:

```javascript
async function getJoke() {
    const response = await fetch("/api/joke");   // wait for the answer's headers
    const data = await response.json();          // wait for the body, as JSON
    return data.text;
}
```

Forget an `await` and you get the promise itself. Its `.text` is
`undefined`, and nothing crashes, which makes it a sneaky bug. An `async`
function always returns a promise too, so its caller needs `await` as well.

**`fetch` only throws if no answer came at all** (no network, say). A `404`
or `500` is still an answer, so check it:

```javascript
if (!response.ok) {                      // ok is true for 200-299
    throw new Error(data.error || `Request failed (${response.status})`);
}
```

Then the caller's `try` / `catch` can show the message.

**Developer tools.** In the browser press F12. The **Console** shows errors
and anything you `console.log`; the **Network** tab lists every request,
with its status and answer. They're the fastest way to see what really
came back.

## Your tasks

1. Serve the folder (`python3 serve.py`, port 8058). It has a pretend
   weather API for Oslo, Cairo and Rio de Janeiro.
2. Run the checks, then try the widget with the developer tools open.
3. Find the **3** bugs in `starter/weather.js` and fix them. The server and
   the HTML are fine.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass. Three of them:

| Typed | Found |
|-------|-------|
| `Oslo` | `#result`: `Oslo: 3°C, cloudy` |
| `Atlantis` (the server says 404) | `#error`: `no such city: Atlantis` |
| nothing | `#error`: `Type a city first.`, and no request is sent |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Disable the button while a request is on its way, so it can't be sent
twice (`finally` is the place to switch it back on).

## Reflect

- Why didn't the missing `await` cause an error message anywhere?
- What could a user do if the page showed `Request failed (500)` instead
  of nothing?

## Hints

<details><summary>Hint 1</summary>

Add `console.log(data)` in `show()` and look at the Console. What kind of
thing is `data`?

</details>

<details><summary>Hint 2</summary>

Look at what the server sends for Oslo in the Network tab (or in
`serve.py`). What is the temperature field called?

</details>

<details><summary>Hint 3</summary>

In `getWeather`, after reading the JSON: `if (!response.ok) throw new
Error(data.error || \`Request failed (${response.status})\`);`.

</details>
