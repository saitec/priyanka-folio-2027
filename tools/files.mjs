// Looks at the built files without a browser. Gives back a list of plain sentences, one for each thing that is wrong.
import { readFile, readdir, stat } from "node:fs/promises"; import { join } from "node:path"; import { pathToFileURL } from "node:url";
export async function files(dist) {
  const bad = [], all = (await readdir(dist, { recursive: true })).map((f) => f.replaceAll("\\", "/")), has = new Set(all), need = (f, who) => has.has(f) || bad.push(`${who} asks for ${f}, and it isn't there`);
  const c = await import(pathToFileURL(join(dist, "content.js"))), html = await readFile(join(dist, "index.html"), "utf8"), text = JSON.stringify(c);
  // A picture is [name, caption]: every one needs the big file, and photos and renders need the small one too
  const pics = new Set(), walk = (v) => { if (Array.isArray(v) && typeof v[0] === "string" && /^[a-z]\d?_|^f\d$/.test(v[0]) && !v[0].startsWith("r_")) pics.add(v[0]); if (v && typeof v === "object") Object.values(v).forEach(walk); }; walk({ ...c });
  if (pics.size < 40) bad.push(`only ${pics.size} pictures found in content.js`);
  for (const n of pics) { need(`work/${n}.webp`, "content.js"); if (!/plan|elev|dwg|crock$/.test(n)) need(`work/${n}-s.webp`, "content.js"); }
  for (const [m] of c.houses) need(`models/${m}.webp`, "content.js");
  for (const [, f] of html.matchAll(/(?:src|href)="([^"#:]+)"/g)) need(f, "index.html");
  for (const [, id] of html.matchAll(/href="#([^"]+)"/g)) if (!html.includes(`id="${id}"`)) bad.push(`a link goes to #${id}, and nothing has that name`);
  if (!html.includes(`mailto:${c.email}`)) bad.push("the email in index.html is not the one in content.js");
  for (const f of all) { const s = await stat(join(dist, f)); if (s.isFile() && s.size > 400 * 1024) bad.push(`${f} is ${Math.round(s.size / 1024)} KB, the limit is 400`); }
  if (/[\u2014]/.test(html + text)) bad.push("there is a long dash in the words");
  return bad;
}
