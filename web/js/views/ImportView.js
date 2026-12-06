/*
===============================================================================
 views/ImportView.js  -  bring data in from Strava, Garmin and files
===============================================================================

 Three ways in:

   Strava    connect your account once (with your own free Strava API app),
             then "Sync" downloads new activities. See backend/strava.py.
   Garmin    Garmin has no API for personal use, so export from Garmin
             Connect (CSV, GPX or TCX) and drop the file here.
   Files     drop or choose any number of files: Strava's bulk export zip,
             GPX, TCX, any CSV, or a Kiro backup.

 Every file is previewed first (POST /api/import/preview) and nothing is
 saved until you press Import. What the preview asks depends on the file:

   Activities   for each type (Run, Ride ...): which metric it goes into
                (an existing one, a new one, or skip) and what number to
                log (distance, time, count ...). The answers are remembered
                for that source, so the next import or sync just works.
   Spreadsheet  which column is the date (and the time, value, notes or
                metric name, if there are such columns), and which metric
                the rows go into.
   Backup       how much is in it; Restore brings it all back.

 Below that, a history of every import and sync.
===============================================================================
*/

import AppIcon from "../components/AppIcon.js";
import { api, uploadForPreview } from "../api.js";
import { state, loadTrackers, dataChanged, toast, toastError } from "../store.js";
import { formatDate, nextColor } from "../util.js";

/** Where a type's activities go: an existing metric, a new one, or nowhere. */
function choiceFor(mapping) {
    if (!mapping.tracker) return "skip";
    if (mapping.create || !state.trackers.some((t) => t.name === mapping.tracker)) return "new";
    return `existing:${mapping.tracker}`;
}

export default {
    name: "ImportView",
    components: { AppIcon },
    props: { query: { type: Object, default: () => ({}) } },
    data() {
        return {
            state,
            strava: null,
            stravaForm: { client_id: "", client_secret: "" },
            busy: false,
            dragging: false,
            queue: [],          // files waiting to be previewed
            preview: null,      // what's being reviewed now
            rows: [],           // activities: one row per type
            table: null,        // spreadsheet choices
            miles: false,       // Garmin CSV distances are in miles
            history: [],
        };
    },
    async created() {
        // Strava sends you back here after you approve (or don't).
        if (this.query.strava === "connected") toast("Strava connected. Press Sync to download your activities.");
        if (this.query.strava_error) toast(`Strava: ${this.query.strava_error}`, { error: true });
        if (this.query.strava || this.query.strava_error) window.history.replaceState(null, "", "#/import");
        await Promise.all([this.loadStrava(), this.loadHistory()]);
    },
    methods: {
        // ---- Strava -------------------------------------------------------------
        async loadStrava() {
            try {
                this.strava = await api("GET", "/api/strava");
                this.stravaForm.client_id = this.strava.client_id;
            } catch (error) {
                toastError(error);
            }
        },
        async saveStravaApp() {
            try {
                this.strava = await api("PUT", "/api/strava", this.stravaForm);
                this.stravaForm.client_secret = "";
                toast("Saved. Now press Connect to approve Kiro on Strava.");
            } catch (error) {
                toastError(error);
            }
        },
        async sync(full = false) {
            this.busy = true;
            try {
                const result = await api("POST", "/api/strava/sync", { full });
                toast(`Strava: ${result.fetched} activities checked, ${result.added} added, ${result.updated} updated.`);
                if (result.unmapped) {
                    this.show(result.unmapped);       // ask where new activity types go
                }
                dataChanged();
                await Promise.all([this.loadStrava(), this.loadHistory()]);
            } catch (error) {
                toastError(error);
            }
            this.busy = false;
        },
        async disconnect() {
            if (!confirm("Disconnect Strava? Activities already imported stay.")) return;
            this.strava = await api("DELETE", "/api/strava");
        },

        // ---- Files --------------------------------------------------------------
        onDrop(event) {
            this.dragging = false;
            this.addFiles(event.dataTransfer.files);
        },
        addFiles(files) {
            this.queue.push(...files);
            if (!this.preview) this.next();
        },
        /** Preview the next file in the queue. */
        async next() {
            const file = this.queue.shift();
            if (!file) return;
            this.busy = true;
            try {
                this.show(await uploadForPreview(file));
            } catch (error) {
                toast(`${file.name}: ${error.message}`, { error: true });
                this.next();
            }
            this.busy = false;
        },
        /** Show a preview and set up its choices. */
        show(preview) {
            this.preview = preview;
            this.miles = false;
            if (preview.kind === "activities") {
                this.rows = preview.types.map((type) => ({
                    ...type,
                    choice: choiceFor(type.mapping),
                    newName: type.mapping.tracker || type.type.toLowerCase(),
                    field: type.mapping.field,
                    create: type.mapping.create,
                }));
            }
            if (preview.kind === "table") {
                const guess = preview.guess;
                // The file's name without its extension: "sleep.csv" -> "sleep".
                const stem = (preview.filename || "").replace(/\.[^.]*$/, "").trim().toLowerCase();
                // Reuse a metric only when the file name or the value column
                // names it; otherwise default to a new metric named after
                // the file, so data never lands in an unrelated metric.
                const valueHeader = guess.value !== null ? (preview.headers[guess.value] || "").toLowerCase() : "";
                const match = state.trackers.find((t) => stem.includes(t.name) || valueHeader.includes(t.name));
                let target = "new";
                if (guess.tracker !== null) target = "column";
                else if (match) target = `existing:${match.name}`;
                this.table = {
                    columns: { ...guess },
                    target,
                    newName: match ? "" : stem.slice(0, 40),
                    newKind: "number",
                    dateOrder: "mdy",
                };
            }
        },
        cancel() {
            this.preview = null;
            this.next();
        },

        /** Turn the activity rows into the mapping the backend expects. */
        activityMapping() {
            const mapping = {};
            for (const row of this.rows) {
                if (row.choice === "skip") {
                    mapping[row.type] = { tracker: null, field: row.field };
                } else if (row.choice === "new") {
                    const unit = this.preview.fields[row.field].unit;
                    mapping[row.type] = {
                        tracker: row.newName.trim().toLowerCase(),
                        field: row.field,
                        create: {
                            ...(row.create ?? { icon: "pulse", color: nextColor(state.trackers) }),
                            kind: row.field === "count" ? "count" : "number",
                            unit,
                            settings: { aggregate: "sum" },
                        },
                    };
                } else {
                    mapping[row.type] = { tracker: row.choice.slice("existing:".length), field: row.field };
                }
            }
            return mapping;
        },

        async commit() {
            const p = this.preview;
            let body;
            if (p.kind === "activities") {
                body = { kind: "activities", source: p.source, filename: p.filename, activities: p.activities,
                         mapping: this.activityMapping(), miles: this.miles };
            } else if (p.kind === "table") {
                const t = this.table;
                body = {
                    kind: "table", filename: p.filename, rows: p.rows, date_order: t.dateOrder,
                    columns: { ...t.columns, tracker: t.target === "column" ? t.columns.tracker : null },
                };
                if (t.target === "new") {
                    body.tracker = t.newName.trim().toLowerCase();
                    body.create = { kind: t.newKind, color: nextColor(state.trackers), icon: "check" };
                } else if (t.target !== "column") {
                    body.tracker = t.target.slice("existing:".length);
                }
            } else {
                body = { kind: "backup", filename: p.filename, backup: p.backup };
            }

            this.busy = true;
            try {
                const result = await api("POST", "/api/import/commit", body);
                toast(`Imported: ${result.added} added, ${result.updated} updated, ${result.skipped} skipped.`);
                await loadTrackers();
                dataChanged();
                await this.loadHistory();
                this.preview = null;
                this.next();
            } catch (error) {
                toastError(error);
            }
            this.busy = false;
        },

        async loadHistory() {
            try {
                this.history = await api("GET", "/api/imports");
            } catch (error) {
                toastError(error);
            }
        },
        sample(rows) {
            return rows.slice(0, 5);
        },
        formatDate,
    },
    template: `
        <section class="page">
            <header class="page_header">
                <div>
                    <h1>Import &amp; sync</h1>
                    <p class="muted">Bring in workouts and data from other apps. Nothing is saved until you check it.</p>
                </div>
            </header>

            <!-- Review step: shown while a file or sync is waiting for choices -->
            <article v-if="preview" class="panel review">
                <header class="panel_header">
                    <h2>
                        <template v-if="preview.kind === 'activities'">
                            {{ preview.activities.length }} activities
                            <span class="muted">from {{ preview.filename || preview.source }}</span>
                        </template>
                        <template v-else-if="preview.kind === 'table'">
                            {{ preview.rows.length }} rows <span class="muted">from {{ preview.filename }}</span>
                        </template>
                        <template v-else>Kiro backup <span class="muted">{{ preview.filename }}</span></template>
                    </h2>
                    <span v-if="queue.length" class="muted">{{ queue.length }} more file(s) waiting</span>
                </header>

                <!-- Activities: where each type goes -->
                <template v-if="preview.kind === 'activities'">
                    <p class="muted">Choose where each kind of activity goes. Your choices are remembered for next time.</p>
                    <div class="table_wrap">
                        <table class="mapping_table">
                            <thead><tr><th>Activity</th><th>Into metric</th><th>Log</th></tr></thead>
                            <tbody>
                                <tr v-for="row in rows" :key="row.type">
                                    <td>
                                        <strong>{{ row.type }}</strong>
                                        <div class="muted small_text">{{ row.count }} · {{ formatDate(row.first, 'year') }}<template v-if="row.last !== row.first"> – {{ formatDate(row.last, 'year') }}</template></div>
                                    </td>
                                    <td>
                                        <select v-model="row.choice" :aria-label="'Metric for ' + row.type">
                                            <option value="new">New metric…</option>
                                            <option v-for="t in state.trackers" :value="'existing:' + t.name">{{ t.name }}</option>
                                            <option value="skip">Don't import</option>
                                        </select>
                                        <input v-if="row.choice === 'new'" v-model="row.newName" class="new_name"
                                               placeholder="new metric name" :aria-label="'New metric name for ' + row.type">
                                    </td>
                                    <td>
                                        <select v-model="row.field" :disabled="row.choice === 'skip'" :aria-label="'Value for ' + row.type">
                                            <option v-for="(field, key) in preview.fields" :value="key">{{ field.label }}</option>
                                        </select>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    <label v-if="preview.ask_distance_unit" class="toggle">
                        <input type="checkbox" v-model="miles">
                        <span>The distances in this file are in miles (Garmin uses your display units)</span>
                    </label>
                </template>

                <!-- Spreadsheet: which column is what -->
                <template v-else-if="preview.kind === 'table'">
                    <div class="field_row">
                        <label v-for="(label, key) in { date: 'Date', time: 'Time', value: 'Value', notes: 'Notes' }" class="field">
                            <span>{{ label }} column</span>
                            <select v-model="table.columns[key]">
                                <option :value="null">{{ key === 'date' ? 'Choose…' : 'None' }}</option>
                                <option v-for="(header, index) in preview.headers" :value="index">{{ header || ('Column ' + (index + 1)) }}</option>
                            </select>
                        </label>
                        <label class="field">
                            <span>Dates like 03/04</span>
                            <select v-model="table.dateOrder">
                                <option value="mdy">Month first (US)</option>
                                <option value="dmy">Day first</option>
                            </select>
                        </label>
                    </div>
                    <div class="field_row">
                        <label class="field">
                            <span>Into metric</span>
                            <select v-model="table.target">
                                <option v-for="t in state.trackers" :value="'existing:' + t.name">{{ t.name }}</option>
                                <option value="new">New metric…</option>
                                <option value="column">Named in a column…</option>
                            </select>
                        </label>
                        <template v-if="table.target === 'new'">
                            <label class="field"><span>Name</span><input v-model="table.newName" placeholder="e.g. sleep"></label>
                            <label class="field">
                                <span>Kind</span>
                                <select v-model="table.newKind">
                                    <option value="number">Number</option>
                                    <option value="count">Count</option>
                                    <option value="boolean">Yes / No</option>
                                </select>
                            </label>
                        </template>
                        <label v-if="table.target === 'column'" class="field">
                            <span>Metric name column</span>
                            <select v-model="table.columns.tracker">
                                <option :value="null">Choose…</option>
                                <option v-for="(header, index) in preview.headers" :value="index">{{ header }}</option>
                            </select>
                        </label>
                    </div>
                    <div class="table_wrap">
                        <table class="sample_table">
                            <thead><tr><th v-for="header in preview.headers">{{ header }}</th></tr></thead>
                            <tbody><tr v-for="row in sample(preview.rows)"><td v-for="value in row">{{ value }}</td></tr></tbody>
                        </table>
                    </div>
                    <p class="muted small_text">Rows for the same day are combined the way the metric combines a day's entries. Without a value column, each row counts as 1.</p>
                </template>

                <!-- Backup -->
                <template v-else>
                    <p>{{ preview.trackers }} metrics and {{ preview.entries.toLocaleString() }} entries. Restoring adds what's missing and overwrites entries at the same date and time.</p>
                </template>

                <footer class="panel_footer">
                    <button class="button" @click="cancel">Cancel</button>
                    <button class="button primary" :disabled="busy" @click="commit">
                        {{ preview.kind === 'backup' ? 'Restore' : 'Import' }}
                    </button>
                </footer>
            </article>

            <div class="source_grid">
                <!-- Strava -->
                <article class="panel source strava">
                    <header class="panel_header">
                        <h2>Strava</h2>
                        <span v-if="strava?.connected" class="status_pill ok">Connected<template v-if="strava.athlete"> as {{ strava.athlete }}</template></span>
                    </header>
                    <template v-if="strava?.connected">
                        <p class="muted">Last sync: {{ strava.last_sync || 'never' }}</p>
                        <div class="button_row">
                            <button class="button primary" :disabled="busy" @click="sync(false)"><app-icon name="refresh" :size="16" /> Sync new activities</button>
                            <button class="button" :disabled="busy" @click="sync(true)">Sync everything again</button>
                            <button class="button danger" @click="disconnect">Disconnect</button>
                        </div>
                    </template>
                    <template v-else>
                        <ol class="steps">
                            <li>Create a free API app at <a href="https://www.strava.com/settings/api" target="_blank" rel="noopener">strava.com/settings/api</a>. Any name and website will do; set <em>Authorization Callback Domain</em> to <code>localhost</code>.</li>
                            <li>Paste its Client ID and Client Secret here and save.</li>
                            <li>Press Connect and approve. You'll come straight back here.</li>
                        </ol>
                        <form class="field_row" @submit.prevent="saveStravaApp">
                            <label class="field"><span>Client ID</span><input v-model="stravaForm.client_id" inputmode="numeric" autocomplete="off"></label>
                            <label class="field"><span>Client Secret</span><input v-model="stravaForm.client_secret" type="password" autocomplete="off"
                                   :placeholder="strava?.configured ? 'saved' : ''"></label>
                            <button class="button" type="submit">Save</button>
                        </form>
                        <a v-if="strava?.configured" class="button primary" href="/api/strava/connect"><app-icon name="link" :size="16" /> Connect to Strava</a>
                        <p class="muted small_text">Kiro keeps your Strava keys in your own database and only sends them to Strava. Open Kiro at http://localhost:… (not 127.0.0.1) so Strava sends you back correctly.</p>
                    </template>
                </article>

                <!-- Garmin -->
                <article class="panel source">
                    <header class="panel_header"><h2>Garmin</h2></header>
                    <p class="muted">Garmin doesn't offer an API for personal use, so bring Garmin data in as files:</p>
                    <ul class="steps">
                        <li>In Garmin Connect on the web, open <em>Activities → All Activities</em> and use <em>Export CSV</em> for the whole list.</li>
                        <li>Or open a single activity and export it as <em>GPX</em> or <em>TCX</em>.</li>
                        <li>Drop the file below. Re-importing an updated export won't make duplicates.</li>
                    </ul>
                </article>
            </div>

            <!-- Drop zone -->
            <label class="dropzone" :class="{ dragging }"
                   @dragover.prevent="dragging = true" @dragleave="dragging = false" @drop.prevent="onDrop">
                <app-icon name="upload" :size="32" />
                <strong>Drop files here, or click to choose</strong>
                <span class="muted">Strava export (.zip or activities.csv) · Garmin CSV · GPX · TCX · any CSV · Kiro backup (.json)</span>
                <input type="file" multiple accept=".csv,.txt,.zip,.gpx,.tcx,.json" class="visually_hidden"
                       @change="addFiles($event.target.files); $event.target.value = ''">
            </label>

            <!-- History -->
            <article v-if="history.length" class="panel">
                <header class="panel_header"><h2>History</h2></header>
                <div class="table_wrap">
                    <table class="entries_table">
                        <thead><tr><th>When</th><th>Source</th><th>File</th><th class="number">Added</th><th class="number">Updated</th><th class="number">Skipped</th></tr></thead>
                        <tbody>
                            <tr v-for="item in history" :key="item.id">
                                <td>{{ item.created }}</td>
                                <td><span class="source_tag">{{ item.source }}</span></td>
                                <td class="notes_cell">{{ item.filename || 'account sync' }}</td>
                                <td class="number">{{ item.added }}</td>
                                <td class="number">{{ item.updated }}</td>
                                <td class="number">{{ item.skipped }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </article>
        </section>
    `,
};
