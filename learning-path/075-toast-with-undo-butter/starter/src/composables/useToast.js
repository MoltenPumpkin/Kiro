// useToast(): little messages at the bottom of the screen, with Undo.
// See the handout for what each function does.
import { ref } from "vue";

const toasts = ref([]);

export function useToast() {
    function show(message, options = {}) {
        // TODO
        return null;
    }

    function dismiss(id) {
        // TODO
    }

    function undo(id) {
        // TODO
    }

    return { toasts, show, dismiss, undo };
}
