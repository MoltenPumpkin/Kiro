/*
===============================================================================
 web/js/vue.js  -  where the page gets Vue from
===============================================================================

 Vue 3 (vendor/vue.esm-browser.prod.js, MIT license) is kept in the repo, so
 Kiro works offline and needs no build step. This full build includes the
 template compiler, so components can write their HTML as plain strings.

 Every other file imports Vue from here, so moving to a build tool later
 (e.g. Vite with .vue files) only means changing this one line.
===============================================================================
*/

export * from "../vendor/vue.esm-browser.prod.js";
