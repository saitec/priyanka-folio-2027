// The small engine under every model on the page. Each part is a picture ray traced from one isometric camera,
// so moving a part in the room is only moving its picture. Units are metres of the model: x down-right, y up-right, z up.
import sizes from "./models/models.js";
export const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), calm = matchMedia("(prefers-reduced-motion: reduce)");
export const flat = (x, y, z) => [(x + y) * .70711, (y - x) * .40825 + z * .8165];

/* ---------- springs, and one clock for all of them */
export class Spring {
  constructor(x, k = 170, c = 16) { this.x = this.to = x; this.v = 0; this.k = k; this.c = c; }
  step(dt) {
    if (calm.matches) { const d = this.x !== this.to; this.x = this.to; this.v = 0; return d; }
    for (let i = 0; i < 4; i++) { this.v += (this.k * (this.to - this.x) - this.c * this.v) * dt / 4; this.x += this.v * dt / 4; }
    if (Math.abs(this.v) < .004 && Math.abs(this.to - this.x) < .002) { this.x = this.to; this.v = 0; return false; } return true;
  }
}
const live = new Set(); let raf = 0, last = 0;
const tick = (now) => { const dt = Math.min(.033, last ? (now - last) / 1000 : .016); last = now; for (const f of [...live]) if (!f(dt)) live.delete(f); raf = live.size ? requestAnimationFrame(tick) : (last = 0); };
export const wake = (f) => { live.add(f); raf ||= requestAnimationFrame(tick); };
export const seen = (el, f, threshold = .3) => { const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { o.disconnect(); f(); } }, { threshold }); o.observe(el); };

// Lamps are only seen at night, so by day their pictures come last. lampsOn() sends for them
let lamps = document.documentElement.dataset.theme === "dark"; const dim = new Set();
export const lampsOn = () => { lamps = true; for (const i of dim) i.src ||= i.dataset.src; dim.clear(); };

/* ---------- a scene: a box on the page, and the parts in it */
// view: [left, bottom, right, top] of the picture, in metres
export function scene(el, view, { shades = true, free = false } = {}) {
  // free: the size comes from the CSS, and the view zooms and moves inside it. Otherwise the view sets the shape
  const parts = [], eye = view.map((v) => new Spring(v, 70, 15)); let u = 0, dirty = false, box = view;
  const under = document.createElement("div"), over = document.createElement("div"); under.className = "shades"; over.className = "parts"; el.append(under, over);
  const pic = (n, cls) => { const i = new Image(); i.alt = ""; i.draggable = false; i.decoding = "async"; i.className = cls; i.dataset.src = `models/${n}.webp`; return i; };
  let awake = false; const load = (i) => { if (!i || !awake || i.src) return; if (i.className === "glow" && !lamps) dim.add(i); else i.src = i.dataset.src; };
  const near = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; arrive(); }, { rootMargin: "900px" }), arrive = () => { near.disconnect(); awake = true; $$("img", el).forEach(load); }; near.observe(el);
  el.addEventListener("arrive", arrive);   // for a row that scrolls sideways: its far end is wanted as soon as its near end is
  const lay = (i, [cx, cy, w, h], X, Y, k = 1) => { i.style.width = w * u + "px"; i.style.height = h * u + "px"; i.style.transform = `translate(${(X + cx * k - w / 2 - box[0]) * u}px,${(box[3] - Y - cy * k - h / 2) * u}px)${k === 1 ? "" : ` scale(${k})`}`; };
  const draw = (p) => {
    if (!u) return; const x = p.x + p.dx.x, y = p.y + p.dy.x, z = p.z + p.dz.x, [X, Y] = flat(x, y, z), s = sizes[p.n]; if (!s) return;
    lay(p.body, [s.x, s.y, s.w, s.h], X, Y, p.k.x * (p.base || 1)); p.wrap.style.opacity = p.o.x < 1 ? clamp(p.o.x, 0, 1) : "";
    if (p.glow) p.glow.style.cssText = p.body.style.cssText;
    if (p.shade) { const g = p.floor, [a, b] = flat(x, y, g), up = clamp((z - g) / 5, 0, 1); lay(p.shade, s.shade || sizes[p.was].shade, a, b, p.k.x * (p.base || 1)); p.shade.style.opacity = clamp(p.o.x, 0, 1) * (1 - up) ** 2; }
  };
  const S = {
    el, parts, get u() { return u; }, get view() { return box; }, look(v) { eye.forEach((s, i) => s.to = v[i]); S.wake(); },
    add(n, x = 0, y = 0, z = 0, o = {}) {
      const s = sizes[n] || {}, p = { n, x, y, z, floor: 0, size: [4, 4, 2.6], dx: new Spring(0), dy: new Spring(0), dz: new Spring(0), k: new Spring(1), o: new Spring(1, 120, 20), ...o };
      p.wrap = document.createElement("div"); p.wrap.className = "part"; p.body = pic(n, "body"); if (s.glow || o.dim) p.wrap.classList.add("lit"); p.wrap.append(p.body);
      if (s.glow) p.wrap.append(p.glow = pic(n + "-glow", "glow")); if (s.shade && shades && o.shade !== false) under.append(p.shade = pic(n + "-shade", "shade")); else p.shade = null;
      over.append(p.wrap); [p.body, p.glow, p.shade].forEach(load); parts.push(p); draw(p); S.sort(); return p;
    },
    // the same thing in another state (a fridge open, a bath full): swap the picture once the new one is ready
    async turn(p, n) {
      p.want = n; const s = sizes[n]; if (!s) return; const one = pic(n, "body"), lit = s.glow && pic(n + "-glow", "glow"); for (const i of [one, lit]) if (i) i.src = i.dataset.src;
      await Promise.all([one, lit].map((i) => i && i.decode().catch(() => {}))); if (p.want !== n || p.n === n) return;
      p.was ??= p.n; p.n = n; p.body.replaceWith(one); p.body = one; if (p.glow && lit) { p.glow.replaceWith(lit); p.glow = lit; } if (p.shade && s.shade) p.shade.src = `models/${n}-shade.webp`; draw(p);
    },
    has: (n) => n in sizes,
    drop(p) { parts.splice(parts.indexOf(p), 1); p.wrap.remove(); p.shade?.remove(); },
    // far things first. order wins if it is given
    sort() { if (dirty) return; dirty = true; queueMicrotask(() => { dirty = false; const d = (p) => p.order ?? (p.x - p.y) / 4 + p.z / 2.6; [...parts].sort((a, b) => d(a) - d(b)).forEach((p, i) => p.wrap.style.zIndex = i + 1); }); },
    go: (dt) => { let on = false; if (free) { let m = false; for (const s of eye) if (s.step(dt)) m = true; if (m) { on = true; S.fit(); } } for (const p of parts) { let m = false; for (const q of ["dx", "dy", "dz", "k", "o"]) if (p[q].step(dt)) m = true; if (m) { draw(p); on = true; } } S.each?.(); return on; },
    wake() { wake(S.go); }, draw() { parts.forEach(draw); },
    fit() {
      if (free) { const w = el.clientWidth, h = el.clientHeight, [a, b, c, d] = eye.map((s) => s.x), n = Math.min(w / (c - a), h / (d - b)); if (!n) return; u = n; const X = (a + c) / 2, Y = (b + d) / 2; box = [X - w / 2 / u, Y - h / 2 / u, X + w / 2 / u, Y + h / 2 / u]; parts.forEach(draw); S.sized?.(u); return; }
      const n = el.clientWidth / (box[2] - box[0]); if (n && n !== u) { u = n; el.style.aspectRatio = `${box[2] - box[0]}/${box[3] - box[1]}`; parts.forEach(draw); S.sized?.(u); } },
    // what is under the pointer: the outline of a box, seen from this camera
    hit(e) {
      const r = el.getBoundingClientRect(), X = (e.clientX - r.left) / u + box[0], Y = box[3] - (e.clientY - r.top) / u;
      return [...parts].filter((p) => !p.still && p.o.x > .5).sort((a, b) => b.wrap.style.zIndex - a.wrap.style.zIndex).find((p) => { const [a, b] = flat(p.x + p.dx.x, p.y + p.dy.x, p.z + p.dz.x), [w, d, h] = p.size, q = X - a, t = Y - b, m = Math.abs(q), W = (w + d) * .35355; return m < W && t > m * .577 - W * .577 && t < h * .8165 + (W - m) * .577; });
    },
    px: ([X, Y]) => [(X - box[0]) * u, (box[3] - Y) * u],
  };
  if (!free) el.style.aspectRatio = `${box[2] - box[0]}/${box[3] - box[1]}`; new ResizeObserver(S.fit).observe(el); S.fit(); return S;
}
// wind up, let go, overshoot, settle
export const hop = (S, p, h = 5) => { p.dz.v += h; p.k.v += .5; S.wake(); };
export const drag = (el, move, on = () => {}, off = () => {}) => el.addEventListener("pointerdown", (e) => {
  if (e.button || on(e) === false) return; el.setPointerCapture(e.pointerId); const m = (q) => move(q, e), up = (q) => { el.removeEventListener("pointermove", m); el.removeEventListener("pointerup", up); el.removeEventListener("pointercancel", up); off(q, e); };
  el.addEventListener("pointermove", m); el.addEventListener("pointerup", up); el.addEventListener("pointercancel", up);
});
// sideways only, and only once it is clearly sideways, so a finger can still scroll the page. tap: it never moved
export const swipe = (el, { on = () => {}, move, tap = () => {} }) => { let go = false; drag(el, (q, s) => { const x = q.clientX - s.clientX, y = q.clientY - s.clientY, d = s.pointerType === "mouse" && Math.abs(y) > Math.abs(x) ? -y : x; if (!go && Math.abs(d) > 8) go = true; if (go) move(d, q); }, (s) => { go = false; on(s); }, (q) => { if (!go && q.type === "pointerup") tap(q); }); };
// the same presses for a keyboard: a row of names that shows up when you tab to it
export const reach = (el, names, f) => { const d = document.createElement("div"); d.className = "reachable"; names.forEach((t, i) => { const b = document.createElement("button"); b.type = "button"; b.textContent = t; b.onclick = () => f(i); d.append(b); }); el.append(d); for (const e of ["pointerdown", "keydown"]) d.addEventListener(e, (q) => q.stopPropagation()); return d; };
export const keys = (el, f) => el.addEventListener("keydown", (e) => { const d = { ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1, PageUp: 4, PageDown: -4, Home: -99, End: 99 }[e.key]; if (d) { e.preventDefault(); f(d); } });
