// The loading screen, on good days and bad ones. Gives back a list of plain sentences, one for each thing that is wrong.
export async function loading(b, at) {
  const bad = [], is = (ok, what) => { if (!ok) bad.push(what); }, waits = (p) => p.evaluate(() => document.documentElement.classList.contains("wait")), open = (p, ms) => p.waitForFunction(() => !document.documentElement.classList.contains("wait"), null, { timeout: ms }).then(() => true, () => false);
  const visit = async (f, before) => { const x = await b.newContext({ viewport: { width: 390, height: 844 } }), p = await x.newPage(); await before?.(p); await p.goto(at, { waitUntil: "commit" }); await f(p); await x.close(); };
  // A good day: nothing shows before it is ready, and once it opens every picture by day is there, from top to bottom
  await visit(async (p) => {
    let kb = 0; p.on("response", async (r) => { kb += (await r.body().catch(() => "")).length / 1024; });
    await p.waitForSelector("#wait"); is(await waits(p) && !await p.locator("h1").isVisible(), "the page shows before it is ready"); is(await open(p, 20000), "the page never opens"); kb = Math.round(kb);
    console.log(`loaded before it opens: ${kb} KB`); is(kb > 500 && kb < 7000, `it loads ${kb} KB before it opens, the limit is 7000`);
    const gaps = await p.evaluate(() => [...document.querySelectorAll("header img, main img")].filter((i) => i.className !== "glow" && i.src && !(i.complete && i.naturalWidth)).map((i) => i.src.split("/").pop())); is(!gaps.length, "still missing when it opens: " + gaps.join(", "));
    const tiny = await p.evaluate(() => [...document.querySelectorAll("main *")].filter((e) => [...e.childNodes].some((n) => n.nodeType === 3 && n.data.trim()) && e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 12).map((e) => e.textContent.trim().slice(0, 30))); is(!tiny.length, "text under 12px: " + tiny.join(", "));
  });
  // One file never answers: after a while there is a button, and it works
  await visit(async (p) => { await p.locator("#now").waitFor({ state: "visible", timeout: 15000 }).catch(() => {}); is(await waits(p), "it opens with a file still on its way"); await p.locator("#now").click({ timeout: 3000 }).catch(() => is(false, "no button for a slow visitor")); is(await open(p, 2000), "the button for a slow visitor doesn't open the page"); }, (p) => p.route("**/models/roof.webp", () => {}));
  // And if nobody presses it, the page opens by itself
  await visit(async (p) => is(await open(p, 29000), "one file that never answers keeps the page shut"), (p) => p.route("**/models/roof.webp", () => {}));
  // A file is missing, or the code never comes
  await visit(async (p) => is(await open(p, 15000), "one missing file keeps the page shut"), (p) => p.route("**/work/m_bath-s.webp", (r) => r.abort()));
  await visit(async (p) => { is(await open(p, 8000), "without its code the page stays shut"); is(await p.locator("h1").isVisible(), "without its code there are no words"); }, (p) => p.route("**/app.js", (r) => r.abort()));
  console.log(bad.length ? `loading: ${bad.length} wrong` : "loading: all good"); return bad;
}
