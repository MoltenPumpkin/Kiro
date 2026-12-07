// useStoredSetting(key, fallback): a ref kept in localStorage (as JSON).
//
//   const theme = useStoredSetting("locker.theme", "system");
//
// TODO: it crashes on broken data, doesn't check what it loads, and never saves.
import { ref } from "vue";

export function useStoredSetting(key, fallback) {
    const saved = localStorage.getItem(key);
    return ref(saved === null ? fallback : JSON.parse(saved));
}
