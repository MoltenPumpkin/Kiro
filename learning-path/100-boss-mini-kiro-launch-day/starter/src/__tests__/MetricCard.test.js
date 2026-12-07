// MetricCard with Vue Test Utils: what it shows, what it emits.
import { mount } from "@vue/test-utils";
import { expect, test } from "vitest";

import MetricCard from "../components/MetricCard.vue";

const card = (metric) => mount(MetricCard, { props: { metric } });

test("+1 on a count emits add 1", async () => {
    const wrapper = card({ name: "Water", kind: "count", color: "#338ced", value: 2 });
    expect(wrapper.find(".metric-value").text()).toBe("2");
    await wrapper.find(".plus").trigger("click");
    expect(wrapper.emitted("log")).toEqual([["add", 1]]);
});

test("a number is sent as a number, and the box empties", async () => {
    const wrapper = card({ name: "Sleep", kind: "number", color: "#9b6dff", value: null });
    await wrapper.find(".number-input").setValue("7.5");
    await wrapper.find("form").trigger("submit");
    expect(wrapper.emitted("log")).toEqual([["set", 7.5]]);
    expect(wrapper.find(".number-input").element.value).toBe("");
});

test("a blank number sends nothing", async () => {
    const wrapper = card({ name: "Sleep", kind: "number", color: "#9b6dff", value: null });
    await wrapper.find("form").trigger("submit");
    expect(wrapper.emitted("log")).toBeUndefined();
    expect(wrapper.find(".hint").text()).toBe("Type a number first");
});

test("the toggle flips a yes / no", async () => {
    const wrapper = card({ name: "Stretch", kind: "boolean", color: "#3fbf7f", value: 1 });
    expect(wrapper.find(".toggle").attributes("aria-pressed")).toBe("true");
    await wrapper.find(".toggle").trigger("click");
    expect(wrapper.emitted("log")).toEqual([["set", 0]]);
});
