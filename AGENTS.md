# For agents

Priyanka Kulkarni's portfolio. Plain HTML, CSS and ES modules in `apps/web`. No framework, no server, no keys. `npm run build` copies it to `dist/` and fills in the address.

## Before you say it's done

```bash
npm run build && npm run check
```

About a minute. `node tools/check.mjs 2/4` runs one quarter. After a visible change run `npm run pictures` and look at the pictures, by day, at night and on the phone.

## Where things are

- Words and pictures: `content.js` (captions, dates, facts) and `index.html` (headlines, contact).
- One section is one numbered block in `app.js` and one block in `style.css`.
- `scene.js` is the engine: `scene(el, view)`, `S.add(model, x, y, z)`, `S.turn(part, "name-b")` for a second state. Units are metres, z is up.
- `load.js` is the loading screen. `opened` resolves when the page opens.
- `models/models.js` is written by `packages/oven/bake.py`. Never edit it.
- Going live: `.github/workflows/site.yml`, `tools/deploy.sh`, `tools/verify-live.mjs`.

## Never

1. Invent a fact, number, client, award or quote. Leave it out and say what is missing.
2. Call a render a photo. The tag comes from the file name, see `kind()` in `app.js`.
3. Use a path that starts with `/`. The site lives in a sub-folder, and the checks serve it from one.
4. Edit or force-push `gh-pages`, or force-push `main`.
5. Add tracking, cookies, or files from other sites.
6. Write long dashes, or paragraphs. Few words is the point.
7. Assume Priyanka's pronouns. Use the name.

## Tricky parts

- Model file endings: `-glow` is the lamps in the dark, `-shade` the shadow, `-b` the second state. By day the lamps load last, `lampsOn()` asks for them.
- The page is hidden while `<html>` has the class `wait`. Anything new that shows by day must be in the list in `load.js`: images in the page and names in `content.js` are found by themselves.
- Never let one file hold the page shut. `tools/loading.mjs` tests that.
- `calm.matches` means less motion: go straight to the end.
- One tap does one thing. The card ignores the tap that opened it.
- Test by keyboard too. Every scene has hidden buttons, see `reach()`.
- After baking `home0`, run `packages/oven/glow.py` on its lamps.

## Done means

The checks pass, you looked at the pictures, new facts have a source, and the README is still true.
