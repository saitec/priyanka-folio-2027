# Changing the site

## Fix a word, with nothing to install

1. On GitHub, open `apps/web/content.js` for captions, dates and facts, or `apps/web/index.html` for headlines.
2. Press the pencil and change the words. Leave the quote marks and commas alone.
3. Press **Commit changes**, then **Propose changes**, then **Create pull request**.
4. Wait for the green tick and press **Merge**. It's live a few minutes later.

## The proper way

```bash
npm install
```

```bash
npm run dev
```

Open http://localhost:4173 and work on a branch. When you're happy:

```bash
npm run build
```

```bash
npm run check
```

Then open a pull request.

## Common jobs

**Swap a picture.** Replace the file in `apps/web/work/`, and its small copy ending in `-s`. Keep the names. Keep the large one under 400 KB and the small one 640 pixels wide.

**Add a project fact.** Find `projects` in `content.js`. Each project has a short list. Two or three facts is plenty.

**Add a job.** Add a line at the end of `years` in `content.js`. The staircase has nine stairs, so a tenth job needs a tenth stair: see `job8` in `packages/oven/things.py`. The headline says fourteen years, so check that too.

**Name one of the "Facade design" houses.** Find it in `houses` in `content.js` and change the two texts after its model name.

**Change a colour.** The first lines of `style.css` have them all, first by day, then at night. Look at both.

## Looking at somebody else's change

- Open it on a phone, by day and at night.
- Is every new fact something Priyanka said?
- Is it still short? This site has very few words on purpose.
- Is the tick green?

## You see this, do that

| You see | Do this |
| --- | --- |
| "content.js asks for work/x.webp, and it isn't there" | The file is missing or spelled differently. Capital letters count |
| "work/x.webp is 900 KB, the limit is 400" | Save it smaller, 1600 pixels wide is enough |
| "the email in index.html is not the one in content.js" | Change it in both |
| "still missing when it opens" | A picture didn't load. Check its name |
| "too wide by 12" | Something is wider than the screen. Usually a long word |
| The live page is old | Wait ten minutes, then reload without cache. Then look at the Actions tab |
| A red cross on "live" | Open it. If it only timed out, press **Re-run failed jobs** |
