# Priyanka Kulkarni, 2027

The portfolio of Priyanka Kulkarni, an architect and interior designer in Bangalore.

**Hosted version: [saitec.github.io/priyanka-folio-2027](https://saitec.github.io/priyanka-folio-2027/)**

![A see-through plastic house with four floors, next to the words: I design homes, room by room](docs/pictures/hero-laptop.jpg)

It's a set of see-through toy houses. You can take one apart, press a room to see one Priyanka designed, lift the floor plans off each other, and build your own home at the end.

| At night | Build yours | On a phone |
| --- | --- | --- |
| ![Twenty small buildings with their windows lit](docs/pictures/town-night.jpg) | ![An empty plot with two rooms on it](docs/pictures/build-laptop.jpg) | <img src="docs/pictures/hero-phone.jpg" width="190" alt="The top of the page on a phone"> |

There's a picture of every part, by day, at night and on a phone, in [the tour](docs/tour.md).

## What's on the page

1. **The house.** Press the button and it comes apart. Press a room and it does something: the fridge opens, the bath fills, somebody climbs the stairs. A real room comes up beside it.
2. **One house, four moods.** The Maheshwari Residence, floor by floor.
3. **Drawn, rendered, on site.** One cabinet, one kitchen, one headboard. Drag from the drawing to the real thing.
4. **The plans.** Three floors of the Nagesh Residence, lifting off each other.
5. **One shape, seven rooms.** The arches in Sandeep and Mounika's house.
6. **Six houses.** Small models beside the pictures they were made from.
7. **The town.** Twenty projects, twenty buildings.
8. **Fourteen years.** One stair for each job.
9. **What Priyanka does.** Six things you can press.
10. **Build yours.** Pick rooms, stack them, and send the result by email.

The lamp at the top turns on the night. The bell turns on the sound.

## Start it on your computer

You need [Node](https://nodejs.org) 22 or newer. There are no accounts and no keys.

```bash
npm install
```

```bash
npm run dev
```

Open http://localhost:4173. Change a file, reload, and there it is.

## Where things are

```
apps/web/          the website itself: plain HTML, CSS and JavaScript
  index.html       headlines, contact details
  content.js       pictures, captions, dates, project facts
  style.css        how it looks
  app.js           what each section does, one block each
  scene.js         how the models move
  load.js          the loading screen
  models/          the 3D models, as pictures
  work/            Priyanka's renders, photos and drawings
packages/oven/     the Python that makes the 3D models
tools/             build, checks, pictures, going live
docs/              the tour and its pictures
```

## I want to change something

| I want to change | Go to |
| --- | --- |
| A caption, a date, a fact about a project | `apps/web/content.js` |
| A headline | `apps/web/index.html` |
| The email address | `content.js` and `index.html`. The checks tell you if they differ |
| The phone number | `index.html` |
| A colour, by day or at night | the top of `apps/web/style.css` |
| Which picture a room opens | `rooms` in `content.js` |
| A picture | `apps/web/work/`, see below |
| A 3D model | `packages/oven/`, see below |

**To add a picture:** save it as a `.webp` in `apps/web/work/`. Put a copy 640 pixels wide next to it, with `-s` at the end of its name. So `n_day.webp` and `n_day-s.webp`. Then write its name and caption in `content.js`. Drawings don't need the small copy.

Start the name with the letter of the project (`m_`, `n_`, `s_`, `a_`), and end drawings with `plan`, `elev` or `dwg`. The page reads the name to decide if the tag says Render, Photo or Drawing.

## The loading screen

The page shows about a hundred and fifty pictures, and it looks broken with half of them. So it waits.

![A small house filling with colour from the ground up](docs/pictures/loading.jpg)

A small house fills up while everything loads, about 3 MB. Then the page opens in one piece, with nothing missing. Three things keep people from getting stuck:

- After 7 seconds there's a button to go in anyway.
- After 25 seconds the page opens by itself.
- If a file is missing, or the code breaks, the page opens without it.

The lamps for the night and the largest pictures come afterwards, quietly. People who ask their browser to save data don't get the large ones until they press them.

It all lives in `apps/web/load.js`.

## How it goes live

Push to `main`. That's all.

GitHub builds the site and runs every check. If they pass, the site goes onto a branch called `gh-pages`, and GitHub serves it from there. Then a last step downloads every file from the live address and compares it with what was built. If one is different, you get a red cross.

If a check fails, nothing changes. The old version stays up.

**Switching it on.** Pages is on for this repo. If you copy it somewhere new and the address doesn't answer after ten minutes, do this. Open **Settings**, then **Pages**, choose **Deploy from a branch**, and pick `gh-pages` and `/ (root)`.

**Undoing something.** Find the commit on GitHub, press **Revert**, and merge it. The old version is back in a few minutes. Don't edit `gh-pages` by hand, the next push writes over it.

### Using a real domain

1. At the place where the domain was bought, point it at GitHub. [GitHub's guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) has the exact values.
2. Add a file called `apps/web/CNAME` with one line in it, the domain. Push.
3. In **Settings**, then **Pages**, tick **Enforce HTTPS** once it lets you.

The old site at priyankas-portfolio.simple-host.app is separate. Nothing here changes it.

## The checks

```bash
npm run build
```

```bash
npm run check
```

It takes about a minute. The first time, it needs a browser: `npx playwright install chromium`.

It opens the finished site and behaves like a visitor, at six screen sizes and once more with motion turned off. It takes the house apart, opens rooms, drags the drawing, lifts the plans, climbs the stairs, builds a home, and looks at the email it would send. It also makes sure that:

- every picture the page asks for exists, and none is over 400 KB
- the page never slides sideways, even at 320 pixels
- nothing is missing when the loading screen goes away
- a file that never arrives doesn't keep the page shut
- everything also works from a keyboard
- a home somebody built is still there when they come back

After a change you can see, take the pictures again:

```bash
npm run pictures
```

Then look at them. A check can't tell you that something is ugly.

## Making a 3D model

The models look like 3D running in the browser. They're pictures. Each one is a few lines of Python, built in Blender and lit like a real plastic toy. All of them are seen from the same angle, without perspective, so the page can slide a room up or sideways and it still looks right.

Each model is photographed on white and again on black. What changes between the two is what you'd see through the plastic. That's why the same picture works by day and at night.

- Rooms: `packages/oven/rooms.py`
- Priyanka's own houses and joinery: `packages/oven/real.py`
- Everything else: `packages/oven/things.py`

The commands are at the top of `packages/oven/bake.py`. One model takes a minute or so. All of them take about an hour.

## If you're an AI agent

Read [AGENTS.md](AGENTS.md). It's one page: the commands, where things are, and what never to do.

## If you're a person

Read [CONTRIBUTING.md](CONTRIBUTING.md). The smallest change takes two minutes in the browser, with nothing to install.

## Keep in mind

- **Don't make things up.** The facts come from Priyanka's 2026 site. If you add a number, a name or an award, Priyanka should have said it.
- **The pictures are Priyanka's, and the homes belong to clients.** This repo is public. That doesn't make them free to use.
- **The email address and phone number are public**, so expect some spam.
- **It starts by day for everybody.** The page remembers if you switch on the night.
- **A home somebody builds stays in their own browser.** Nothing is sent until they press send, and then it opens their own email.
- **There's no tracking and no cookies.**

## Once a month

1. Open the live page on a real phone and go to the end.
2. Press the email button and see that the address is right.
3. Read the last job in `years` in `content.js`. Is it still true?
4. Look at the **Actions** tab. The last run should be green.

## Still not perfect

- Most pictures are renders. Photos of finished homes would do more for this site than anything else here.
- Size, year and status are missing for most projects.
- Three of the six houses are only called "Facade design", because their names weren't known.
- The tags Render, Photo and Drawing were chosen by looking. Priyanka should check them.
- The small models were made by eye, not measured.
- One picture, the living room in Ajay and Ritu's apartment, has a small sparkle mark in it. A clean copy would be better.

## Thanks

The renderer, the sounds and the typeface are other people's work. They're in [THIRD-PARTY.md](THIRD-PARTY.md).
