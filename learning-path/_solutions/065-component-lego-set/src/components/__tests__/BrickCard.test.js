// My own tests for BrickCard.vue. Run them with:  npm run test:mine
import { mount } from "@vue/test-utils";
import { describe, expect, test } from "vitest";

import BrickBadge from "../BrickBadge.vue";
import BrickCard from "../BrickCard.vue";

const RED = { name: "Red 2x4", color: "#d62828", studs: 8, count: 12 };

describe("BrickCard", () => {
    test("shows the name and count", () => {
        const wrapper = mount(BrickCard, { props: { brick: RED } });
        expect(wrapper.find(".name").text()).toBe("Red 2x4");
        expect(wrapper.find(".count").text()).toBe("x12");
    });

    test("passes colour and studs to its badge", () => {
        const wrapper = mount(BrickCard, { props: { brick: RED } });
        expect(wrapper.findComponent(BrickBadge).props()).toEqual({ color: "#d62828", studs: 8 });
    });

    test("says when a brick is out of stock", () => {
        const wrapper = mount(BrickCard, { props: { brick: { ...RED, count: 0 } } });
        expect(wrapper.find(".count").text()).toBe("Out of stock");
        expect(wrapper.classes()).toContain("out");
    });
});
