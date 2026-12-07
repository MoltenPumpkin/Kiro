// weather.js: the weather widget. Asks /api/weather?city=... and shows it.

const form = document.querySelector("#ask");
const input = document.querySelector("#city");
const result = document.querySelector("#result");
const error = document.querySelector("#error");

/** The weather for `city`, from the server. Throws an Error with the
 *  server's message if the server says no. */
async function getWeather(city) {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.error || `Request failed (${response.status})`);
    }
    return data;
}

async function show(event) {
    event.preventDefault();               // a form would reload the page
    const city = input.value.trim();
    if (!city) {
        result.textContent = "";
        error.textContent = "Type a city first.";
        return;
    }
    error.textContent = "";
    result.textContent = "Loading...";
    try {
        const data = await getWeather(city);
        result.textContent = `${data.city}: ${data.temperature}°C, ${data.sky}`;
    } catch (problem) {
        result.textContent = "";
        error.textContent = problem.message;
    }
}

form.addEventListener("submit", show);
