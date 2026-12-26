// npm run build: copies apps/web to dist, and puts the full address where shared links need it. SITE_URL says what the address is.
import { cp, readFile, rm, writeFile } from "node:fs/promises";
const at = (p) => new URL(p, import.meta.url), url = (process.env.SITE_URL || "http://localhost:4173").replace(/\/$/, "") + "/";
await rm(at("../dist"), { recursive: true, force: true }); await cp(at("../apps/web"), at("../dist"), { recursive: true });
let h = await readFile(at("../dist/index.html"), "utf8"); const was = h;
h = h.replace(/<meta name="claude:search"[^>]*>\n/, "").replace('content="og.jpg">', `content="${url}og.jpg">\n<meta property="og:url" content="${url}">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="canonical" href="${url}">`);
if (!h.includes(url + "og.jpg")) throw new Error("index.html has no og:image line to fill in"); await writeFile(at("../dist/index.html"), h);
await writeFile(at("../dist/404.html"), `<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>No room here</title><body style="margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:16px;font:500 20px system-ui;background:#fcfcfc;color:#17161c"><img src="${url}models/home0.webp" alt="" width="180"><p style="margin:0">There's no room here.</p><a href="${url}" style="color:inherit">Back to the house</a>`);
console.log("dist/ is ready for " + url);
