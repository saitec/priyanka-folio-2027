import { floors, whole, pieces, apartment, plates, nagesh, arches, houses, rooms as real, years, does, projects, email } from "./content.js";
import { $, $$, lampsOn, clamp, calm, flat, Spring, wake, seen, scene, hop, drag, swipe, reach } from "./scene.js";
import { opened, load } from "./load.js";
import { start, play, setMuted } from "./vendor/tonette/vanilla.js";
const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };
const isLine = (n) => /plan|elev|dwg|crock$/.test(n), small = (n) => `work/${n}${isLine(n) ? "" : "-s"}.webp`;
const kind = (n) => isLine(n) ? "Drawing" : /site$|existing/.test(n) ? "Photo" : n === "m_palette" ? "Palette" : "Render";
const say = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const facts = (m) => projects[m] ? `<ul class="facts">${projects[m].map((t) => `<li>${say(t)}</li>`).join("")}</ul>` : "";
const wait = (ms) => new Promise((ok) => setTimeout(ok, calm.matches ? 0 : ms)), phone = matchMedia("(max-width: 760px)");

/* ---------- sound: quiet until asked for */
start({ sounds: {
  pop: { material: "plastic", strike: .5, pitch: 320, decay: 70, volume: .4 }, slide: { material: "plastic", strike: .3, pitch: 180, click: .5, clickTone: 2600, clickLength: 90, swell: .4, decay: 60, volume: .3 },
  ding: { material: "metal", strike: .5, pitch: 880, decay: 380, room: .12, volume: .26 }, knock: { material: "wood", strike: .6, pitch: 240, decay: 90, volume: .5 },
} });
{ const b = $("#sound"); let loud = store.get("pk-sound") === "on"; const tell = () => { setMuted(!loud); b.ariaPressed = loud; b.dataset.tip = loud ? "Sound on" : "Sound off"; }; tell(); b.onclick = () => { loud = !loud; store.set("pk-sound", loud ? "on" : "off"); tell(); if (loud) play("ding"); }; }

/* ---------- day and night */
{ const b = $("#theme"), root = document.documentElement, show = () => b.ariaPressed = root.dataset.theme === "dark"; show();
  new MutationObserver(show).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  b.onclick = () => { root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark"; store.set("pk-sheet", root.dataset.theme); play("toggle"); lampsOn(); };
  const top = $(".top"), f = () => top.classList.toggle("on", scrollY > 8); addEventListener("scroll", f, { passive: true }); f(); }

/* ---------- looking at a picture properly */
const light = $("#light"); let set = [], at = 0;
const look = () => { const [n, c] = set[at]; $("#big").src = `work/${n}.webp`; $("#big").alt = c; $("#big").className = isLine(n) ? "dwg" : ""; $("#cap").textContent = c; $("#prev").hidden = $("#next").hidden = set.length < 2; };
const open = (list, i = 0) => { set = list; at = i; look(); light.showModal(); play("pop"); }, step = (d) => { at = (at + d + set.length) % set.length; look(); };
$("#shut").onclick = () => light.close(); $("#prev").onclick = () => step(-1); $("#next").onclick = () => step(1); light.onclick = (e) => { if (e.target === light || e.target.id === "big") light.close(); };
light.addEventListener("keydown", (e) => { if (e.key === "ArrowRight") step(1); if (e.key === "ArrowLeft") step(-1); });
const screws = `<i class="s"></i><i class="s"></i><i class="s"></i><i class="s"></i>`;
const frame = (list, i, tint = "", big) => { const [n, c] = list[i]; const b = document.createElement("button"); b.type = "button"; b.className = `frame ${tint}${isLine(n) ? " sheet" : ""}`; b.ariaLabel = `${c}. See it bigger`; b.innerHTML = `<img src="${big ? `work/${n}.webp` : small(n)}" alt="" draggable="false" loading="lazy" decoding="async">${/mini/.test(tint) ? "" : `<i class="tag">${kind(n)}</i>`}${/mini|plain/.test(tint) ? "" : screws}`; b.onclick = () => open(list, i); return b; };
const press = (el, f) => { drag(el, () => {}, () => {}, (q, e) => { if (Math.hypot(q.clientX - e.clientX, q.clientY - e.clientY) < 9) f(q); }); };
const point = (S) => S.el.addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") S.el.style.cursor = S.hit(e) ? "pointer" : ""; });

/* ---------- 1. the house: it comes apart, and every room opens on a real one */
{ const el = $("#house"), tall = 2.52, shut = [-6, -3.9, 6, 12.9], wide = [-7.5, -4.7, 7.6, 14.7];
  // where each room stands, how high, and which way it goes when the house comes apart
  const plan = [["stairs", -2, 2, 0, 0, 0, 0], ["living", -2, -2, 0, -1.1, -1.1, 0], ["kitchen", 2, 2, 0, 1.1, 1.1, 0], ["garden", 2, -2, 0, 1.0, -1.0, 0], ["bedroom", -2, 2, 1, 0, 0, 1.0], ["study", 2, 2, 1, 1.1, 1.1, 1.2], ["bath", -2, 2, 2, 0, 0, 2.0], ["roof", -2, 2, 3, 0, 0, 3.1]];
  const S = scene(el, shut, { free: true }), P = {}, pics = plan.map(([n]) => real[n]); let apart = false, up = -1; const card = document.createElement("div"); card.className = "peek"; el.append(card); let born = 0;
  // the tap that opens the card must not go on and press it
  card.addEventListener("click", (e) => { if (e.detail && performance.now() - born < 450) { e.stopPropagation(); e.preventDefault(); } }, true);
  // with a picture out, the house moves over and leaves it a space of its own. On a phone the picture sits at the foot of the screen
  const aside = () => { const W = el.clientWidth, H = el.clientHeight, w = card.offsetWidth + 56, b = -3.9, t = 13.4; if (phone.matches || !W) return [-6.3, b, 6.3, t]; const u = Math.min(H / (t - b), (W - w) / 12.4); return [-6.2, b - (H / u - t + b) / 2, -6.2 + W / u, t + (H / u - t + b) / 2]; };
  plan.forEach(([n, x, y, l], i) => { const p = P[n] = S.add(n, x, y, l * tall, { size: n === "garden" ? [4, 4, .3] : n === "roof" ? [4.2, 4.2, 1.6] : [4, 4, 2.5], shade: l === 0 }); p.o.x = p.o.to = 0; p.dz.x = p.dz.to = 7; });
  const pose = () => { const o = plan[up]; plan.forEach(([n, x, y, l, a, b, c], i) => { const p = P[n], k = apart ? 1 : i === up ? .62 : 0; p.dx.to = a * k; p.dy.to = b * k; p.dz.to = (apart ? c : 0) + (o && !o[4] && x === o[1] && y === o[2] && l > o[3] ? .9 : 0); p.dz.k = 120; }); S.look(apart ? wide : up >= 0 ? aside() : shut); };
  const place = () => { if (up < 0) return; if (phone.matches) { card.style.transform = ""; return; } const p = P[plan[up][0]], Y = S.px(flat(p.x + p.dx.x, p.y + p.dy.x, p.z + p.dz.x + 1.1))[1], w = card.offsetWidth, h = card.offsetHeight; card.style.transform = `translate(${el.clientWidth - w - 24}px,${clamp(Y - h * .5, 96, el.clientHeight - h - 30)}px)`; };
  S.each = place; S.sized = place; new ResizeObserver(() => { if (up >= 0) pose(); }).observe(el);
  const life = (i, on) => { if (i < 0) return; const n = plan[i][0]; if (S.has(n + "-b")) S.turn(P[n], on ? n + "-b" : n); };
  const pick = (i) => { life(up, false); up = i === up ? -1 : i; life(up, true); born = performance.now(); card.replaceChildren(); if (up >= 0) { const f = frame(pics, up, ["sky", "jade", "honey", "leaf", "wine", "grape", "aqua", "tang"][up]); f.append(Object.assign(document.createElement("span"), { textContent: pics[up][1] })); card.append(f); hop(S, P[plan[up][0]], 5); if (phone.matches) { const over = el.getBoundingClientRect().bottom - (innerHeight - card.offsetHeight - 24); if (over > 0) scrollBy({ top: Math.min(over, el.getBoundingClientRect().top - 70), behavior: calm.matches ? "auto" : "smooth" }); } } rooms8.forEach((b, j) => b.ariaPressed = j === up); pose(); place(); };
  const rooms8 = $$("button", reach(el, plan.map(([n]) => n[0].toUpperCase() + n.slice(1)), (i) => { pick(i); play("pop"); }));
  new IntersectionObserver(([e]) => { if (!e.isIntersecting && up >= 0) pick(up); }, { threshold: 0 }).observe(el);
  const spread = (on) => { apart = on; if (up >= 0) pick(up); pose(); $("#apart").textContent = on ? "Put it back" : "Take it apart"; $("#apart").ariaPressed = on; };
  (async () => { await opened; await wait(150); for (const [n] of plan) { const p = P[n]; p.o.to = 1; p.dz.to = 0; p.dz.k = 150; p.dz.c = 15; S.wake(); await wait(110); } el.dataset.ready = ""; })();
  $("#apart").onclick = () => { spread(!apart); play("slide"); };
  let was = false; swipe(el, { on: () => was = apart, move: (d) => { const on = was ? Math.abs(d) < 70 : Math.abs(d) > 70; if (on !== apart) { spread(on); play("slide"); } }, tap: (q) => { let p = S.hit(q); const r = el.getBoundingClientRect(), t = P.stairs, [tx, ty] = S.px(flat(t.x - .1, t.y - .7, t.z + .75));
    // shut, the stairs only show through the glass in front of them, so a press on the pink treads is meant for them
    if (!apart && up < 0 && Math.hypot(q.clientX - r.left - tx, q.clientY - r.top - ty) < Math.max(20, r.width * .035)) p = t;
    const i = plan.findIndex(([n]) => P[n] === p); if (i >= 0) { pick(i); play("pop"); } else if (up >= 0) pick(up); } }); card.addEventListener("pointerdown", (e) => e.stopPropagation());
  point(S); }

/* ---------- 2. Maheshwari: the page scrolls, the floors slide out */
{ const el = $("#tower"), S = scene(el, [-5.3, -3.7, 3.1, 12.2]), far = -1.65, tabs = $("#floors"), view = $("#towerView"), sec = $(".tower"), H = 2.9, stick = $(".stick"); let now = -2;
  const P = floors.map((f, i) => S.add(f.model, 0, 0, i * H, { size: [4, 4, 2.5], shade: i === 0 }));
  tabs.innerHTML = [...floors].map((f, i) => `<button type="button" data-i="${i}">${f.name}</button>`).reverse().join("");
  const show = (i) => { if (i === now) return; const first = now === -2; now = i; const f = floors[i], list = f ? f.pics : whole;
    P.forEach((p, j) => { p.dx.to = j === i ? far : 0; p.dy.to = j === i ? far : 0; p.dz.to = i >= 0 && j > i ? .5 : 0; p.dx.k = p.dy.k = 110; }); S.wake();
    $$("button", tabs).forEach((b) => b.ariaPressed = +b.dataset.i === i); if (!first) play("slide");
    const a = document.createElement("div"), fit = matchMedia("(max-width: 1100px)").matches ? 5 : 6; a.className = "shot"; a.append(frame(list, 0, f ? ["jade", "wine", "leaf", "aqua"][i] : "sky", true));
    if (f) { const t = document.createElement("div"); t.className = "thumbs"; t.style.setProperty("--n", clamp(list.length - 1, 4, fit)); list.slice(1, fit + 1).forEach((_, k) => { const b = frame(list, k + 1, "mini"), more = list.length - fit - 1; if (k === fit - 1 && more > 0) b.insertAdjacentHTML("beforeend", `<b>+${more + 1}</b>`); t.append(b); }); const c = document.createElement("p"); c.textContent = f.mood; a.append(c, t); }
    else { a.classList.add("both"); a.append(frame(list, 1, "rose", true)); a.insertAdjacentHTML("beforeend", "<p>Before: pink brick.</p><p>Proposed: white stone.</p>"); }
    const put = () => { if (now === i) view.replaceChildren(a); }; first ? put() : Promise.race([Promise.all($$("img", a).map((m) => { m.loading = "eager"; return m.decode().catch(() => {}); })), new Promise((ok) => setTimeout(ok, 420))]).then(put); };
  const go = () => { const r = sec.getBoundingClientRect(), room = r.height - stick.offsetHeight; if (room < 40) return; const p = clamp(-r.top / room, 0, 1); show(Math.min(3, Math.floor(p * 5) - 1)); };
  addEventListener("scroll", go, { passive: true }); show(-1); go();
  const jump = (i) => { const r = sec.getBoundingClientRect(), room = r.height - stick.offsetHeight; if (room < 40) return show(i); scrollTo({ top: scrollY + r.top + room * (i + 1.5) / 5, behavior: calm.matches ? "auto" : "smooth" }); };
  tabs.onclick = (e) => { const b = e.target.closest("button"); if (b) jump(+b.dataset.i); }; press(el, (q) => { const p = S.hit(q); if (p) { hop(S, p, 5); jump(P.indexOf(p)); } }); point(S); }

/* ---------- 3. three pieces of joinery: a cabinet with real drawers, a hob wall, a bed */
{ const S = scene($("#cabinet"), [-3.5, -2.75, 3.3, 4.35]), body = S.add("cab-body", 0, 0, 0, { order: 0, size: [4, 1.2, 3.5] }), D = [0, 1, 2].map((i) => S.add(`cab-d${i}`, 0, 0, 0, { order: 1 + i, still: true })), door = S.add("cab-door", 0, 0, 0, { order: 5, still: true }); let now = -1, pulled = 1;
  const kit = [[body, ...D, door], [S.add("j_kitchen", 0, 0, 0, { size: [4, 1.4, 3.3] })], [S.add("j_bed", 0, 0, 0, { size: [4, 2.6, 2] })]], wipe = $("#wipe"), v = new Spring(1, 60, 14), pick = $("#pieces"); let imgs = [];
  kit.flat().forEach((p) => { p.o.x = p.o.to = 0; p.dz.k = 140; p.dz.c = 15; }); S.draw();
  wipe.innerHTML = `<div class="in"></div><i class="tag"></i><input type="range" min="0" max="200" value="100" aria-label="From drawing, to render, to site">${screws}`; const inp = $("input", wipe), box = $(".in", wipe), tag = $(".tag", wipe), stages = ["Drawn", "Rendered", "On site"];
  $("#stages").innerHTML = stages.map((t, i) => `<button type="button" data-v="${i}">${t}</button>`).join("");
  const draw = () => { const x = clamp(v.x, 0, 2); if (imgs[1]) { imgs[1].style.clipPath = `inset(0 ${100 - clamp(x, 0, 1) * 100}% 0 0)`; imgs[2].style.clipPath = `inset(0 ${100 - clamp(x - 1, 0, 1) * 100}% 0 0)`; } wipe.style.setProperty("--x", (x === 0 || x === 2 ? x / 2 : x % 1) * 100 + "%"); wipe.classList.toggle("moving", x % 1 > .01 && x % 1 < .99); const n = Math.round(clamp(v.to, 0, 2)); $$("#stages button").forEach((b, i) => b.ariaPressed = n === i); if (imgs[n]) tag.textContent = kind(pieces[now].steps[n][0]); }, go = (dt) => { const on = v.step(dt); draw(); return on; };
  const to = (n) => { v.to = n; inp.value = n * 100; wake(go); };
  const pull = (n) => { pulled = n === pulled ? -1 : n; D.forEach((d, j) => { d.dy.to = j === pulled ? -1.15 : 0; d.dy.k = 130; d.dy.c = 13; }); door.dx.to = pulled === 1 ? 1.86 : 0; S.wake(); };
  const show = (i, quiet) => { if (i === now) return; now = i; const p = pieces[i]; kit.forEach((k, j) => k.forEach((q) => { q.o.to = j === i ? 1 : 0; if (j === i && !quiet) q.dz.x = 2.2; q.dz.to = 0; })); if (i === 0) { pulled = -1; setTimeout(pull, quiet ? 0 : 350, 1); } S.wake(); $$("button", pick).forEach((b, j) => b.ariaPressed = j === i);
    box.innerHTML = p.steps.map(([n, c]) => `<img class="${isLine(n) ? "dwg " : ""}${n}" src="work/${n}.webp" alt="${say(c)}" draggable="false" decoding="async">`).join(""); imgs = $$("img", box); if (!quiet) { play("slide"); v.x = 0; } to(1); draw(); };
  inp.oninput = () => { v.to = v.x = inp.value / 100; draw(); }; $("#stages").onclick = (e) => { const b = e.target.closest("button"); if (b) { to(+b.dataset.v); play("pop"); } };
  let from = 0; swipe(wipe, { on: () => from = v.x, move: (d) => { v.x = v.to = clamp(from + d / wipe.clientWidth, 0, 2); inp.value = v.x * 100; draw(); }, tap: () => { to((Math.round(v.to) + 1) % 3); play("pop"); } });
  pick.innerHTML = pieces.map((p) => `<button type="button">${p.name}</button>`).join(""); $$("button", pick).forEach((b, i) => b.onclick = () => show(i)); show(0, true);
  press(S.el, (q) => { const r = S.el.getBoundingClientRect(), X = (q.clientX - r.left) / S.u + S.view[0]; if (now === 0) { pull(clamp(Math.floor((X * 1.4142 + .55) / 1.24 + 1.5), 0, 2)); play("slide"); } else { hop(S, kit[now][0], 5); play("pop"); } }); S.el.style.cursor = "pointer";
  apartment.forEach((_, i) => $("#apartment").append(frame(apartment, i, "plain"))); }

/* ---------- 4. floor plans that lift off each other */
{ const S = scene($("#plates"), [-3.4, -2.5, 4.3, 6.5]), P = plates.map((_, i) => S.add(`plan${i}`, 0, 0, i * .36, { order: i, size: [3, 4.6, .3], shade: i === 0 })), inp = $("#lift");
  const tags = plates.map(([, c]) => { const t = document.createElement("span"); t.className = "plate"; t.textContent = c.split(" ")[0]; S.el.append(t); return t; }); S.each = S.sized = () => P.forEach((p, i) => { const [x, y] = S.px(flat(1.55, 2.32, p.z + p.dz.x + .15)); tags[i].style.transform = `translate(${x + 10}px,${y}px) translateY(-50%)`; tags[i].style.opacity = clamp(p.dz.x * 1.2 + (i ? 0 : P[1].dz.x), 0, 1); }); S.each();
  const go = (n) => { P.forEach((p, i) => { p.dz.to = i * n * 2; p.dz.k = 120 - i * 22; p.dz.c = 13; }); S.wake(); }; inp.oninput = () => go(inp.value / 100);
  seen(S.el, () => { inp.value = 100; go(1); play("slide"); }, .45); let from = 0; swipe(S.el, { on: () => from = +inp.value, move: (d) => { inp.value = clamp(from + d / 2.4, 0, 100); go(inp.value / 100); }, tap: (q) => { const p = S.hit(q); if (p) open(plates, P.indexOf(p)); } }); S.el.style.cursor = "grab";
  nagesh.forEach((_, i) => $("#nPair").append(frame(nagesh, i, "plain"))); }

/* ---------- 5. arches */
{ const S = scene($("#arcs"), [-5.1, -3.4, 3.2, 5.2]), P = arches.map((_, i) => S.add(`arch${i}`, 0, 0, 0, { order: i, size: [6.2 - i * .8, 1.15, 4.35 - i * .41] })), pick = $("#arcPick"), view = $("#arcView"), tint = ["rose", "tang", "lemon", "leaf", "aqua", "sky", "grape"]; let now = -1, out = false;
  const show = (i, quiet) => { now = i; P.forEach((p, j) => { p.dy.to = out ? -j * 1.2 : -j * .02; p.dz.to = j === i && out ? .7 : 0; p.dy.k = 90 - j * 6; p.dy.c = 11; }); S.wake(); $$("button", pick).forEach((b, j) => b.ariaPressed = j === i); const f = frame(arches, i, tint[i] + " arch", true); view.replaceChildren(f); if (!quiet) play("pop"); };
  pick.innerHTML = arches.map((a, i) => `<button type="button" class="dot ${tint[i]}"><span>${a[2]}</span></button>`).join(""); $$("button", pick).forEach((b, i) => b.onclick = () => show(i)); show(1, true);
  seen(S.el, () => { out = true; show(now, true); play("slide"); }, .4); press(S.el, (q) => { const p = S.hit(q); if (p) show(P.indexOf(p)); }); point(S); }

/* ---------- 6. six real houses, modelled small */
const allHouses = houses.map((h) => h[3][0]);
{ const row = $("#street"), view = $("#face"); let now = -1; const kids = [];
  const show = (i, quiet) => { if (i === now) return; now = i; const [m0, name, place, pics] = houses[i]; kids.forEach(({ b, S, p }, j) => { b.ariaPressed = j === i; p.dz.to = j === i ? .28 : 0; p.k.to = j === i ? 1.08 : 1; if (j === i && !quiet) p.dz.v += 8; S.wake(); });
    const d = document.createElement("div"); d.className = "strip"; d.innerHTML = `<div class="tell"><h3>${say(name)}</h3><p>${place}</p>${facts(m0)}</div>`; const r = document.createElement("div"); r.className = "wall"; r.dataset.n = pics.length; pics.forEach((_, k) => r.append(frame(pics, k, "plain", true))); $$("img", r).forEach((m) => { const f = () => m.parentElement.style.setProperty("--a", m.naturalWidth / m.naturalHeight); m.complete && m.naturalWidth ? f() : m.onload = f; }); d.append(r); view.replaceChildren(d); if (pics.length === 1 && !phone.matches) { const e = document.createElement("div"); e.className = "scene twin"; r.append(e); const T = scene(e, [-1.75, -1.15, 1.95, 3.85]), q = T.add(houses[i][0], 0, 0, 0, { base: m0 === "r_maheshwari" ? .84 : 1 }); q.dz.x = calm.matches ? 0 : 1.2; q.dz.k = 150; q.dz.c = 13; press(e, () => { hop(T, q, 7); play("pop"); }); T.wake(); } if (!quiet) play("pop"); };
  houses.forEach(([m, name], i) => { const b = document.createElement("button"); b.type = "button"; b.ariaLabel = name; b.innerHTML = `<span class="scene"></span>`; row.append(b); const S = scene($(".scene", b), [-1.74, -1.1, 1.9, 3.7]), p = S.add(m, 0, 0, 0, { base: m === "r_maheshwari" ? .84 : 1 }); p.dz.k = 190; p.dz.c = 11; kids.push({ b, S, p }); b.onclick = () => show(i); }); show(0, true);
  const eye = new IntersectionObserver(([e]) => { if (e.isIntersecting) { eye.disconnect(); $$(".scene", row).forEach((q) => q.dispatchEvent(new Event("arrive"))); } }, { rootMargin: "900px" }); eye.observe(row); }

/* ---------- 7. the town */
{ const n = 5, d = 2.75, S = scene($("#town"), [-10.4, -6.7, 11, 8.6]), kinds = ["home0", "home1", "home2", "home3", "home4"], cells = [];
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) cells.push([x, y]); const skip = new Set(["4,4", "2,2", "0,4", "4,0", "0,0"]), big = new Set(["1,3", "3,3"]), mine = { "1,0": 0, "3,0": 1, "2,1": 2, "4,1": 3, "0,1": 4, "3,2": 5 }; let k = 0; S.add("base", 0, 0, 0, { order: -99, still: true, dim: true });
  const T = cells.filter((c) => !skip.has(c + "")).map(([x, y]) => { const t = big.has(x + "," + y), h = mine[x + "," + y], p = S.add(t ? "tower" : h !== undefined ? houses[h][0] : kinds[(k++ * 3 + y) % 5], (x - 2) * d, (y - 2) * d, 0, { size: t ? [1.8, 1.8, 4] : h !== undefined ? [2.3, 2.3, 3] : [2, 2, 2.2], base: h === 0 ? .72 : 1 }); p.house = h; p.big = t; if (h === undefined) p.wrap.classList.add("quiet"); p.o.x = p.o.to = 0; p.dz.x = p.dz.to = 5; return p; });
  const mast = S.add("crane-mast", 0, 0, 0, { size: [1.6, 1.6, 5.4] }), load = S.add("crane-load", 0, 0, 0, { order: 99, still: true }); load.dx.k = 14; load.dx.c = 5; let side = false, only = -1;
  const swing = () => { side = !side; load.dx.to = side ? -1.5 : .6; S.wake(); };
  seen(S.el, async () => { for (const p of [...T].sort((a, b) => (a.x - a.y) - (b.x - b.y))) { p.o.to = 1; p.dz.to = 0; S.wake(); await wait(55); } S.el.dataset.done = ""; swing(); }, .25);
  const nums = $$("#nums button"); nums.forEach((b, i) => b.onclick = async () => { only = only === i ? -1 : i; nums.forEach((q, j) => q.ariaPressed = j === only); S.el.classList.toggle("some", only >= 0); T.forEach((p) => p.wrap.classList.toggle("off", only >= 0 && p.big !== (only === 1))); play("pop"); if (only < 0) return; for (const p of T.filter((p) => p.big === (only === 1))) { hop(S, p, only ? 11 : 7); await wait(28); } });
  const kids = houses.map((_, h) => T.find((p) => p.house === h)); reach(S.el, houses.map((h) => h[1]), (h) => { hop(S, kids[h], 9); play("pop"); setTimeout(open, calm.matches ? 0 : 380, allHouses, h); });
  press(S.el, (q) => { const p = S.hit(q); if (!p) return; if (p === mast) { swing(); play("slide"); return; } hop(S, p, 9); play("pop"); if (p.house !== undefined) setTimeout(open, calm.matches ? 0 : 380, allHouses, p.house); }); point(S); }

/* ---------- 8. fourteen years of stairs */
{ const d = 1.72, S = scene($("#stairs"), [-2.3, -1.7, 12.7, 11.1]), top = (i) => .5 + i * .28; let now = -1;
  const steps = years.map((_, i) => S.add(`step${i}`, 0, i * d, 0, { size: [2.7, 1.7, top(i)], order: -i * 3 })), jobs = years.map((_, i) => S.add(`job${i}`, -.62, i * d, top(i), { order: -i * 3 + 1, still: true, base: 1.5 }));
  const me = S.add("me", 0, 0, top(0), { still: true, order: 1.5, base: 1.25 });
  const show = (i, quiet) => { i = clamp(i, 0, years.length - 1); if (i === now) return; now = i; me.y = 0; me.z = 0; me.order = -i * 3 + 2; S.sort(); me.dx.to = .66; me.dy.to = i * d; me.dz.to = top(i); me.dy.k = 90; me.dy.c = 17; me.dz.k = 150; me.dz.c = 13; if (!quiet) { me.dz.v += 6; play("knock"); }
    jobs.forEach((p, j) => { p.o.to = j <= i ? 1 : 0; p.dz.to = j <= i ? 0 : .6; p.k.to = j === i ? 1.12 : 1; }); S.wake(); const [a, b, c] = years[i]; $("#job").innerHTML = `<b>${a}</b><p>${say(c)}</p><span>${say(b)}</span>`; $("#down").disabled = i === 0; $("#up").disabled = i === years.length - 1; };
  me.dz.x = me.dz.to = top(0); jobs.forEach((p, i) => { p.o.x = p.o.to = i ? 0 : 1; }); show(0, true);
  $("#up").onclick = () => show(now + 1); $("#down").onclick = () => show(now - 1); press(S.el, (q) => { const p = S.hit(q); if (p) show(steps.indexOf(p)); }); point(S);
  let climbed = false; seen(S.el, async () => { for (let i = 1; i < years.length; i++) { await wait(520); if (climbed) return; show(i, true); if (!calm.matches) { me.dz.v += 6; S.wake(); } } }, .5); for (const e of ["pointerdown", "keydown"]) $(".climb").addEventListener(e, () => climbed = true); }

/* ---------- 9. what Priyanka does */
// press one and it does its job: the drawing stands up, the chair turns, the samples fan out, the lamp turns the whole page's lights
does.forEach(([n, w, t, v], k) => {
  const li = document.createElement("li"); li.innerHTML = `<button type="button" aria-label="${w}" aria-pressed="false"><span class="scene"></span></button><h3>${w}</h3><p>${t}</p>`; $("#shelf").append(li);
  const b = $("button", li), S = scene($(".scene", li), v), joint = n === "joint", under = n === "hat" ? S.add("home0", 0, 0, 0, { order: 0, base: .5 }) : null, p = S.add(joint ? "joint-b" : n, 0, 0, 0, { order: 1 }), q = joint ? S.add("joint-a", 0, 0, 0, { order: 0 }) : null; let on = false;
  p.dz.k = 200; p.dz.c = 11; if (joint) p.dz.x = p.dz.to = 1.5; if (under) under.o.x = under.o.to = 0;
  b.onclick = () => { on = !on; b.ariaPressed = on; play(joint && on ? "knock" : "pop"); if (n === "pendant") return $("#theme").click(); if (joint) { p.dz.to = on ? 0 : 1.5; S.wake(); return; } if (under) { under.o.to = on ? 1 : 0; p.dz.to = on ? 1.75 : 0; S.wake(); return; } S.turn(p, on ? n + "-b" : n).then(() => hop(S, p, 6)); };
  li.onpointerenter = (e) => { if (e.pointerType === "mouse") { p.dz.v += 3; S.wake(); } };
});

/* ---------- 10. build yours */
{ const names = { living: "Living", kitchen: "Kitchen", dining: "Dining", bedroom: "Bedroom", bath: "Bath", study: "Study", stairs: "Stairs", garden: "Garden", garage: "Garage", roof: "Roof" }, tall = 2.52, N = 3;
  const el = $("#plot"), S = scene(el, [-8.9, -5.3, 8.9, 11.6]), tray = $("#tray"), queue = []; let hand = "living", rooms = [], ghost = -1, mineNow = false, faint = null;
  const pad = document.createElementNS("http://www.w3.org/2000/svg", "svg"); pad.classList.add("pad"); el.prepend(pad); const at = (i) => [(i % N - 1) * 4.05, (1 - Math.floor(i / N)) * 4.05], flatRoom = (n) => n === "garden" || n === "roof";
  tray.innerHTML = Object.entries(names).map(([k, v]) => `<button type="button" data-k="${k}" aria-pressed="${k === hand}"><img src="models/${k}.webp" alt="" loading="lazy" draggable="false"><span>${v}</span></button>`).join("");
  const height = (i) => rooms.filter((r) => r.i === i).length, lid = (i) => rooms.some((r) => r.i === i && flatRoom(r.n));
  const cells = () => { pad.innerHTML = Array.from({ length: N * N }, (_, i) => { const [x, y] = at(i), z = height(i) * tall, q = [[-1.82, -1.82], [1.82, -1.82], [1.82, 1.82], [-1.82, 1.82]].map(([a, b]) => S.px(flat(x + a, y + b, 0)).map((v) => v.toFixed(1)).join()).join(" "); return `<polygon points="${q}" tabindex="0" role="button" data-i="${i}" aria-label="Spot ${i + 1}${z ? `, ${height(i)} high` : ", empty"}"/>`; }).join(""); };
  S.sized = cells;
  const tell = () => { const c = {}; rooms.forEach((r) => c[r.n] = (c[r.n] || 0) + 1); const list = Object.entries(c).map(([k, v]) => `${v > 1 ? v + " × " : ""}${names[k].toLowerCase()}`), high = Math.max(0, ...Array.from({ length: 9 }, (_, i) => rooms.filter((r) => r.i === i && !flatRoom(r.n)).length));
    $("#mine").innerHTML = rooms.length ? `<b>${rooms.length}</b> ${rooms.length === 1 ? "piece" : "pieces"}, ${high || 1} ${high > 1 ? "floors" : "floor"}` : "An empty plot.";
    const grid = [0, 1, 2].map((r) => [0, 1, 2].map((q) => rooms.filter((o) => o.i === r * 3 + q).map((o) => names[o.n]).join(" > ") || "empty").join(" | ")).join("\n");
    $("#mail").href = `mailto:${email}?subject=${encodeURIComponent("A home I'd like to build")}&body=${encodeURIComponent(rooms.length ? `Hi Priyanka,\n\nI built this on your site: ${list.join(", ")}.\n\nThe plot, back row first, ground floor to top:\n${grid}\n\nMy plot or flat is in: \nI'd like to start: \n` : "Hi Priyanka,\n\n")}`; $("#undo").disabled = $("#clear").disabled = !rooms.length; if (!queue.length) store.set("pk-home", JSON.stringify(rooms.map((r) => [r.n, r.i]))); };
  const put = (n, i, quiet) => { const l = height(i); if (l >= 3 || lid(i)) { const p = rooms.filter((r) => r.i === i).at(-1)?.p; if (p) { p.k.v += 2; hop(S, p, 3); } if (!quiet) { play("failure"); $("#mine").textContent = lid(i) ? "Nothing goes on top of that." : "Three floors is the limit."; } return false; } const [x, y] = at(i), p = S.add(n, x, y, l * tall, { size: [4, 4, n === "garden" ? .3 : n === "roof" ? 1.6 : 2.5], shade: l === 0 }); p.dz.x = calm.matches ? 0 : 4; p.o.x = 0; p.dz.k = 190; p.dz.c = 15; rooms.push({ n, i, p }); S.wake(); cells(); tell(); if (!quiet) play("knock"); return true; };
  tray.onclick = (e) => { const b = e.target.closest("button"); if (!b) return; hand = b.dataset.k; $$("button", tray).forEach((q) => q.ariaPressed = q === b); play("pop"); };
  const hint = (i) => { if (faint) S.drop(faint); faint = null; if (i < 0 || height(i) >= 3 || lid(i)) return; const [x, y] = at(i); faint = S.add(hand, x, y, height(i) * tall, { still: true, shade: false }); faint.wrap.classList.add("ghost"); };
  const spot = (q) => { const p = S.hit(q); if (p) return rooms.find((r) => r.p === p).i; const c = document.elementsFromPoint(q.clientX, q.clientY).find((e) => e.dataset?.i && pad.contains(e)); return c ? +c.dataset.i : -1; };
  press(el, (q) => { const i = spot(q); if (i >= 0) { hint(-1); put(hand, i); ghost = -1; } }); el.addEventListener("pointermove", (e) => { const i = spot(e); if (i !== ghost) { ghost = i; $$("polygon", pad).forEach((g, j) => g.classList.toggle("on", j === i)); el.style.cursor = i >= 0 ? "pointer" : ""; hint(e.pointerType === "mouse" ? i : -1); } }); el.addEventListener("pointerleave", () => { ghost = -1; hint(-1); $$("polygon", pad).forEach((g) => g.classList.remove("on")); }); el.addEventListener("keydown", (e) => { if ((e.key === "Enter" || e.key === " ") && e.target.dataset?.i) { e.preventDefault(); const i = +e.target.dataset.i; put(hand, i); $$("polygon", pad)[i].focus(); } });
  const off = () => { const r = rooms.pop(); if (r) S.drop(r.p); }; $("#undo").onclick = () => { off(); cells(); tell(); play("pop"); }; $("#clear").onclick = () => { while (rooms.length) off(); cells(); tell(); play("slide"); };
  let kept = null; try { kept = JSON.parse(store.get("pk-home")); } catch {} const seed = kept?.length ? kept : [["stairs", 0], ["living", 3], ["bedroom", 0]]; queue.push(...seed.filter(([n]) => names[n]));
  tell();   // after the queue is filled, or an empty plot would be saved over a real one
  // touch anything while it is still arriving: a home you saved lands at once, the example simply stops
  for (const e of ["pointerdown", "keydown"]) $(".build").addEventListener(e, () => { if (mineNow) return; mineNow = true; const rest = queue.splice(0); if (kept?.length) for (const [n, i] of rest) put(n, i, true); }, true);
  seen(el, async () => { while (queue.length) { const [n, i] = queue.shift(); put(n, i, true); await wait(160); } }, .25); }
$$("[data-facts]").forEach((e) => e.innerHTML = facts(e.dataset.facts)); load();
