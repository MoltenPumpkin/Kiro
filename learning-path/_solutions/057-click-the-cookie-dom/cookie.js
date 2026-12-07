// cookie.js: the cookie clicker's brain. See the handout for what it does.

const START = { cookies: 0, perClick: 1, cost: 10 };
const KEY = "cookie-game";

const cookie = document.querySelector("#cookie");
const count = document.querySelector("#count");
const perClick = document.querySelector("#per-click");
const upgrade = document.querySelector("#upgrade");
const reset = document.querySelector("#reset");

let state = load();

/** The saved state, or a fresh start if there's none or it makes no sense. */
function load() {
    try {
        const saved = JSON.parse(localStorage.getItem(KEY));
        if (Number.isInteger(saved?.cookies) && saved.cookies >= 0
            && Number.isInteger(saved.perClick) && saved.perClick >= 1
            && Number.isInteger(saved.cost) && saved.cost >= 10) {
            return saved;
        }
    } catch {
        // not JSON: fall through to a fresh start
    }
    return { ...START };
}

function save() {
    localStorage.setItem(KEY, JSON.stringify(state));
}

function draw() {
    count.textContent = state.cookies === 1 ? "1 cookie" : `${state.cookies} cookies`;
    perClick.textContent = `+${state.perClick} per click`;
    upgrade.textContent = `Buy a grandma (cost ${state.cost})`;
    upgrade.disabled = state.cookies < state.cost;
}

cookie.addEventListener("click", () => {
    state.cookies += state.perClick;
    save();
    draw();
});

upgrade.addEventListener("click", () => {
    if (state.cookies < state.cost) {
        return;
    }
    state.cookies -= state.cost;
    state.perClick += 1;
    state.cost *= 2;
    save();
    draw();
});

reset.addEventListener("click", () => {
    state = { ...START };
    save();
    draw();
});

draw();
