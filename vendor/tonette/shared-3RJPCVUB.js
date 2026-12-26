import {
  claim,
  complete,
  getVolume,
  isMuted,
  listen,
  onSettings,
  play,
  setMuted,
  setSounds,
  setVolume,
  withChanges
} from "./shared-CO7UIXIW.js";
import {
  originals
} from "./shared-6WIHRHAR.js";

// package/give.ts
function give({ sounds: sounds2, changes }) {
  if (!changes) {
    setSounds(sounds2);
    return;
  }
  const own = complete(originals, sounds2);
  setSounds(withChanges(own, changes));
  const { all } = changes;
  if (!all) return;
  let gone = false;
  void import("./shared-CJN7ELO7.js").then(({ whole }) => {
    if (gone) return;
    setSounds(withChanges({ ...own, ...whole(own, all) }, changes));
  });
  return () => {
    gone = true;
  };
}

// package/start.ts
var stop;
function begin({ sounds: sounds2, changes, links, typing, hover }, panel) {
  if (typeof window === "undefined") return () => {
  };
  stop?.();
  let gone = false;
  let remove;
  const deaf = listen({ links, typing, hover });
  const given = give({ sounds: sounds2, changes });
  void panel?.().then(({ mount }) => {
    if (!gone) remove = mount({ sounds: sounds2, changes, hover }, { links, typing });
  });
  const mine = () => {
    if (gone) return;
    gone = true;
    deaf();
    given?.();
    remove?.();
    if (stop === mine) stop = void 0;
  };
  return stop = mine;
}

// package/settings.ts
var LABELS = {
  sounds: "Sounds",
  volume: "Volume"
};
var NAME = "tonette-settings";
function css() {
  const accent = "var(--tonette-accent,currentColor)";
  const rest = "color-mix(in srgb,currentColor 22%,transparent)";
  const track = `height:4px;border-radius:2px;background:linear-gradient(to var(--to,right),${accent} var(--at,100%),${rest} 0)`;
  const thumb = `box-sizing:border-box;width:16px;height:16px;border:0;border-radius:50%;background:${accent}`;
  return [
    `{display:grid;gap:4px}`,
    ` label{display:flex;align-items:center;justify-content:space-between;gap:24px;min-height:36px}`,
    ` input{appearance:none;-webkit-appearance:none;box-sizing:border-box;flex:none;margin:0;padding:0;border:0;border-radius:12px;height:24px;background:none;color:inherit;cursor:pointer}`,
    ` input:focus-visible{outline:3px solid color-mix(in srgb,currentColor 30%,transparent);outline-offset:2px}`,
    ` input:disabled{opacity:.4;cursor:default}`,
    ` input[type=checkbox]{width:40px}`,
    ` input[type=checkbox]::before{content:"";display:block;width:100%;height:100%;border-radius:inherit;background:${rest};-webkit-mask:radial-gradient(circle at 28px 12px,#0000 8.5px,#000 9px) -16px 0/56px 24px no-repeat;mask:radial-gradient(circle at 28px 12px,#0000 8.5px,#000 9px) -16px 0/56px 24px no-repeat}`,
    ` input[type=checkbox]:checked::before{background:${accent};-webkit-mask-position:0 0;mask-position:0 0}`,
    ` input[type=range]{width:160px;max-width:60%}`,
    ` input[type=range]::-webkit-slider-runnable-track{${track}}`,
    ` input[type=range]::-moz-range-track{${track}}`,
    ` input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;margin-top:-6px;${thumb}}`,
    ` input[type=range]::-moz-range-thumb{${thumb}}`,
    `:dir(rtl){--to:left}`,
    `:dir(rtl) input[type=checkbox]{transform:scaleX(-1)}`
  ].map((rule) => `.${NAME}${rule}`).concat(
    `@media (pointer:coarse){.${NAME} label{min-height:44px}}`,
    `@media (prefers-reduced-motion:no-preference){.${NAME}[data-ready] input::before{transition:background-color .15s ease-out,-webkit-mask-position .15s ease-out,mask-position .15s ease-out}}`,
    `@media (forced-colors:active){.${NAME} input{appearance:auto;-webkit-appearance:auto}.${NAME} input[type=checkbox]::before{display:none}}`
  ).join("");
}
function connect(root) {
  const [on, level] = root.querySelectorAll("input");
  const show = () => {
    const volume = Math.round(getVolume() * 100);
    on.checked = !isMuted();
    level.disabled = !on.checked;
    level.value = String(volume);
    level.style.setProperty("--at", `${volume}%`);
  };
  show();
  const stop2 = new AbortController();
  const { signal } = stop2;
  on.addEventListener(
    "change",
    () => {
      setMuted(!on.checked);
      if (!isMuted() && !getVolume()) setVolume(0.5);
    },
    { signal }
  );
  level.addEventListener("input", () => setVolume(level.valueAsNumber / 100), {
    signal
  });
  level.addEventListener("change", () => play("tap", {}, level), { signal });
  const off = onSettings(show);
  const soon = requestAnimationFrame(() => root.setAttribute("data-ready", ""));
  return () => {
    stop2.abort();
    off();
    cancelAnimationFrame(soon);
  };
}
function soundSettings(into, { labels } = {}) {
  const root = document.createElement("div");
  root.className = NAME;
  const style = document.createElement("style");
  style.textContent = css();
  root.append(style);
  const row = (words, attributes) => {
    const label = document.createElement("label");
    const input = document.createElement("input");
    for (const [name, value] of Object.entries(attributes))
      input.setAttribute(name, value);
    label.append(words, input);
    root.append(label);
  };
  const { sounds: sounds2, volume } = { ...LABELS, ...labels };
  row(sounds2, { type: "checkbox", role: "switch" });
  row(volume, {
    type: "range",
    step: "5",
    "data-sound": "none",
    "data-plays": "tap"
  });
  into.append(root);
  const stop2 = connect(root);
  return () => {
    stop2();
    root.remove();
  };
}

// package/vanilla.ts
var sounds = originals;
function play2(sound, options) {
  claim();
  return play(sound, options);
}
function start(options = {}) {
  if ("production" !== "production")
    return begin(options, async () => (await import("./own-react.js")).panel());
  return begin(options);
}

export {
  give,
  LABELS,
  NAME,
  css,
  connect,
  soundSettings,
  begin,
  sounds,
  play2 as play,
  start
};
