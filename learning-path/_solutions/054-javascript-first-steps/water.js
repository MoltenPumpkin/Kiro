// water.js: Hammy's water bottle maths, in JavaScript. All amounts in ml.

/** What's still to drink today, never below 0. */
export function leftMl(goal, drunk) {
    return Math.max(0, goal - drunk);
}

/** { full, extraMl }: the full bottles in `left`, and the ml left over.
 *  A bottle of 0 or less throws a RangeError. */
export function bottles(left, bottle) {
    if (bottle <= 0) {
        throw new RangeError("a bottle must hold something");
    }
    return { full: Math.floor(left / bottle), extraMl: left % bottle };
}

/** Progress as a percentage, rounded to 1 decimal place. */
export const percent = (drunk, goal) => Math.round((drunk / goal) * 100 * 10) / 10;

/** The five-line report from assignment 2, joined with "\n".
 *  A goal of 0 or less throws a RangeError. */
export function report(goal, drunk, bottle) {
    if (goal <= 0) {
        throw new RangeError("the goal must be more than 0");
    }
    const left = leftMl(goal, drunk);
    const { full, extraMl } = bottles(left, bottle);
    return [
        `Goal: ${goal} ml`,
        `Drunk so far: ${drunk} ml`,
        `Still to drink: ${left} ml`,
        `That's ${full} full bottles and ${extraMl} ml more.`,
        `Progress: ${percent(drunk, goal)} %`,
    ].join("\n");
}
