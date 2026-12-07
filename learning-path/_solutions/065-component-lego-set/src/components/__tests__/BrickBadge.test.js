// My own tests for BrickBadge.vue. Run them with:  npm run test:mine
import { mount } from "@vue/test-utils";
import { describe, expect, test } from "vitest";

import BrickBadge from "../BrickBadge.vue";

describe("BrickBadge", () => {
    test("shows one stud per stud", () => {
        const wrapper = mount(BrickBadge, { props: { color: "#d62828", studs: 4 } });
        expect(wrapper.findAll(".stud")).toHaveLength(4);
    });

    test("has two studs if not told", () => {
        const wrapper = mount(BrickBadge, { props: { color: "#d62828" } });
        expect(wrapper.findAll(".stud")).toHaveLength(2);
    });

    test("is painted its colour", () => {
        const wrapper = mount(BrickBadge, { props: { color: "#d62828" } });
        expect(wrapper.find(".badge").element.style.background).toBe("rgb(214, 40, 40)");
    });

    test("follows new props", async () => {
        const wrapper = mount(BrickBadge, { props: { color: "#d62828", studs: 1 } });
        await wrapper.setProps({ studs: 6 });
        expect(wrapper.findAll(".stud")).toHaveLength(6);
    });
});
