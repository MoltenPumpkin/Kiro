# Bugs in 058 The Fetch That Never Came Back

There were **3** bugs, all in `weather.js`.

## Bug 1: a missing `await`

- **Where:** `show()`: `const data = getWeather(city);`.
- **What happened:** `getWeather` is `async`, so it returns a promise.
  Without `await`, `data` was the promise, and `data.city`, `data.temp` and
  `data.sky` were all `undefined`. Nothing threw, so nothing complained.
- **Fix:** `const data = await getWeather(city);`.
- **Cases that show it:** every case with a known city.

## Bug 2: reading a field that doesn't exist

- **Where:** `show()`: `${data.temp}`.
- **What happened:** the server calls it `temperature` (see `serve.py`, or
  the Network tab), so the temperature showed as `undefined`.
- **Fix:** `${data.temperature}`.
- **Cases that show it:** "Oslo", "Cairo", "A name with spaces".

## Bug 3: a failed answer treated as weather

- **Where:** `getWeather()`: it returns `data` without looking at
  `response.ok`.
- **What happened:** `fetch` doesn't throw for a 404 or a 500: they're
  answers too. The error object `{"error": "no such city: Atlantis"}` was
  returned as if it were weather.
- **Fix:** after reading the JSON, `if (!response.ok) throw new
  Error(data.error || \`Request failed (${response.status})\`);`. The
  `catch` in `show()` then shows the message.
- **Cases that show it:** "A city the server doesn't know", "The server
  breaks".
