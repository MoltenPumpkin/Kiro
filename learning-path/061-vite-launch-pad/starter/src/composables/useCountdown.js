// useCountdown: a countdown from `from` to 0, one step a second.
//
//   const { left, label, status, running, launch, abort } = useCountdown(10);
//
// Already written: you'll learn how it works in assignments 63 and 64.

import { computed, onUnmounted, ref } from "vue";

export function useCountdown(from = 10) {
    const left = ref(from);
    const running = ref(false);
    const aborted = ref(false);
    let timer = null;

    const label = computed(() => (left.value === 0 ? "Liftoff!" : `T-${left.value}`));
    const status = computed(() => {
        if (running.value) return "Counting down...";
        if (left.value === 0) return "We have liftoff!";
        return aborted.value ? "Aborted" : "Ready";
    });

    function stop() {
        clearInterval(timer);
        running.value = false;
    }

    function launch() {
        if (running.value) return;
        if (left.value === 0) left.value = from;
        aborted.value = false;
        running.value = true;
        timer = setInterval(() => {
            left.value -= 1;
            if (left.value === 0) stop();
        }, 1000);
    }

    function abort() {
        aborted.value = running.value;
        stop();
        left.value = from;
    }

    onUnmounted(stop);
    return { left, label, status, running, launch, abort };
}
