// useStoredSetting(key, fallback, isValid): a ref kept in localStorage (as JSON).
//
//   const theme = useStoredSetting("locker.theme", "system", (v) => ["light", "dark"].includes(v));
//
// Starts with the saved value if there is one, it's JSON, and isValid(value)
// says yes; otherwise with `fallback`. Saves every change.
import { ref, watch } from "vue";

export function useStoredSetting(key, fallback, isValid = () => true) {
    let start = fallback;
    try {
        const text = localStorage.getItem(key);
        if (text !== null) {
            const saved = JSON.parse(text);
            if (isValid(saved)) start = saved;
        }
    } catch {
        // broken JSON: keep the fallback
    }
    const value = ref(start);
    watch(value, (now) => localStorage.setItem(key, JSON.stringify(now)), { deep: true });
    return value;
}
