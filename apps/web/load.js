// The loading screen. Everything the page shows is fetched first, then the page opens in one piece.
// Nobody gets stuck: a file that fails is tried once more and then left, a slow visitor gets a button to go in, and 25 seconds is the most anyone waits.
import * as content from "./content.js"; import sizes from "./models/models.js"; import { $, $$, lampsOn } from "./scene.js";
let go; export const opened = new Promise((ok) => go = ok);
const line = (n) => /plan|elev|dwg|crock$/.test(n), names = new Set();
const walk = (v) => { if (Array.isArray(v) && typeof v[0] === "string" && /^([amsn]_|f\d$)/.test(v[0])) names.add(v[0]); if (v && typeof v === "object") Object.values(v).forEach(walk); }; walk({ ...content });
const get = (src, again = 1) => new Promise((ok) => { const i = new Image(); i.onload = () => i.decode().catch(() => {}).then(() => ok(i)); i.onerror = () => again ? setTimeout(() => get(src, 0).then(ok), 600) : ok(); i.src = src; });
const kept = [];   // so the browser doesn't let go of them before they are used
// a few at a time, so the first ones aren't held up by the last
const fetchAll = async (list, at, each = () => {}) => { const todo = [...list]; await Promise.all(Array.from({ length: at }, async () => { while (todo.length) { kept.push(await get(todo.shift())); each(); } })); };

export async function load() {
  const bar = $("#wait"), word = $("p", bar), now = $("#now"), list = new Set(), night = document.documentElement.dataset.theme === "dark";
  for (const i of $$("header img, main img")) { i.loading = "eager"; const s = i.dataset.src || i.getAttribute("src"); if (s && (night || i.className !== "glow")) list.add(s); }
  for (const n of names) list.add(`work/${n}${line(n) ? "" : "-s"}.webp`);
  let done = 0; const step = () => { const p = Math.round(++done / list.size * 100); bar.style.setProperty("--p", p); bar.setAttribute("aria-valuenow", p); word.textContent = `Building the house, ${p}%`; };
  setTimeout(() => now.hidden = false, 7000);
  await Promise.race([fetchAll(list, 10, step), new Promise((ok) => now.onclick = ok), new Promise((ok) => setTimeout(ok, 25000))]);
  $$(".scene").forEach((e) => e.dispatchEvent(new Event("arrive"))); window.openUp(); document.body.dataset.ready = ""; go();
  // the rest, quietly: lamps, open fridges, and the big pictures
  await new Promise((ok) => setTimeout(ok, 2500)); lampsOn(); if (navigator.connection?.saveData) return;
  await fetchAll([...Object.keys(sizes).filter((n) => /-b$/.test(n)).map((n) => `models/${n}.webp`), ...[...names].filter((n) => !line(n)).map((n) => `work/${n}.webp`)], 3);
}
