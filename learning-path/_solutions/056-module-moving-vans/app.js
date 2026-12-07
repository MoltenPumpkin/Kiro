// app.js: the farm report.
//
//   node app.js totals              eggs per hen
//   node app.js hen NAME            the days one hen laid
//   node app.js best FROM TO        the best hen between two dates

import { LOG } from "./data.js";
import { daysBetween } from "./dates.js";
import { formatBest, formatHen, formatTotals } from "./report.js";

function main(args) {
    const [command, ...rest] = args;
    try {
        if (command === "totals") {
            console.log(formatTotals(LOG));
        } else if (command === "hen" && rest.length === 1) {
            console.log(formatHen(LOG, rest[0]));
        } else if (command === "best" && rest.length === 2) {
            console.log(formatBest(LOG, rest[0], rest[1], daysBetween(rest[0], rest[1])));
        } else {
            console.error("Usage: node app.js totals | hen NAME | best FROM TO");
            process.exitCode = 2;
        }
    } catch (error) {
        console.error(`Sorry: ${error.message}`);
        process.exitCode = 2;
    }
}

main(process.argv.slice(2));
