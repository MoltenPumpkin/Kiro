// useToast(): little messages at the bottom of the screen, with Undo.
//
//   const { toasts, show, dismiss, undo } = useToast();
//   show("Saved", { undo: () => ..., error: false, timeout: 4000 });
//
// Every component shares the same list of toasts.
import { ref } from "vue";

const MAX = 3;
const toasts = ref([]);           // [{ id, message, undo, error }], oldest first
const timers = new Map();         // toast id -> its setTimeout id
let nextId = 1;

export function useToast() {
    function show(message, options = {}) {
        if (typeof message !== "string" || message.trim() === "") {
            return null;
        }
        const error = Boolean(options.error);
        const toast = { id: nextId, message, undo: options.undo ?? null, error };
        nextId += 1;
        toasts.value.push(toast);
        timers.set(toast.id, setTimeout(() => dismiss(toast.id), options.timeout ?? (error ? 8000 : 4000)));
        while (toasts.value.length > MAX) {
            dismiss(toasts.value[0].id);
        }
        return toast.id;
    }

    function dismiss(id) {
        clearTimeout(timers.get(id));
        timers.delete(id);
        toasts.value = toasts.value.filter((toast) => toast.id !== id);
    }

    function undo(id) {
        const toast = toasts.value.find((other) => other.id === id);
        if (!toast) return;
        dismiss(id);
        toast.undo?.();
    }

    return { toasts, show, dismiss, undo };
}
