// My own tests for MetricCard.vue. Run them with:  npm run test:mine
import { mount } from "@vue/test-utils";
import { describe, expect, test } from "vitest";

import MetricCard from "../MetricCard.vue";

const WATER = { name: "Water", kind: "count", aggregate: "sum" };
const WEIGHT = { name: "Weight", kind: "number", aggregate: "last" };

describe("MetricCard", () => {
    test("a count card adds one", async () => {
        const wrapper = mount(MetricCard, { props: { metric: WATER, value: 2 } });
        await wrapper.find(".plus").trigger("click");
        expect(wrapper.emitted("log")).toEqual([["add", 1]]);
    });

    test("can't go below zero", () => {
        const wrapper = mount(MetricCard, { props: { metric: WATER, value: null } });
        expect(wrapper.find(".value").text()).toBe("0");
        expect(wrapper.find(".minus").attributes("disabled")).toBeDefined();
    });

    test("a number card sends what was typed", async () => {
        const wrapper = mount(MetricCard, { props: { metric: WEIGHT, value: 80 } });
        await wrapper.find(".number-input").setValue("79.5");
        await wrapper.find(".number-input").trigger("keydown", { key: "Enter" });
        expect(wrapper.emitted("log")).toEqual([["set", 79.5]]);
    });

    test("a number card refuses words", async () => {
        const wrapper = mount(MetricCard, { props: { metric: WEIGHT } });
        await wrapper.find(".number-input").setValue("lots");
        await wrapper.find(".save").trigger("click");
        expect(wrapper.emitted("log")).toBeUndefined();
        expect(wrapper.find(".card-error").text()).toBe("Type a number.");
    });
});
