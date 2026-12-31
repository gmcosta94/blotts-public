# Blotts

**English** | [Português](README.pt-BR.md)

**A reading log that looks like a bookcase: every book you finish becomes a spine on the shelf.**

Vanilla JavaScript in a single HTML file · runs as a Claude artifact, with a document database and Claude calls · no build step

<p align="center">
  <img src="docs/imagens/estante.png" alt="The bookcase: this year's books as spines, the book being read and the empty slots left to the goal" width="860">
</p>

**[Try it in the browser](https://gmcosta94.github.io/blotts-public/app/)**

> Public showcase of a private repository. **The books here are random**: the titles exist, but the selection, order, years and formats come from [a script](scripts/sortear_livros.py) and describe nobody's reading. The interface is in Portuguese.

## The problem

A spreadsheet is a great place to log books and a dull place to look at them. Blotts keeps the log just as simple (title, author, genre, format, language) and turns it into something worth opening: a shelf that fills up during the year and answers questions the spreadsheet never did.

## Screens

| | |
|---|---|
| ![Insights in dark mode](docs/imagens/insights-escuro.png) | ![Bookcase and insights on the phone](docs/imagens/celular.png) |
| **Insights**: what the last 30 books say, the years side by side, genres that went missing, authors to revisit and rereads. | **Phone**: tabs at the bottom and the same shelf, rearranged to fit. |

## How a spine is drawn

Nothing is an image. Each spine comes from the data:

- **color** is the genre (or the format, or the language: you choose);
- **shape** is the format: Kindle books are slimmer with rounded corners, printed ones vary in height and thickness;
- **lettering** follows the author, so books by the same author match on the shelf;
- **a light band at the foot** marks a book read in English;
- **width grows until the title fits**, so no title is cut.

Some books lean and some lie in stacks. That choice comes from a hash of the title, so a book keeps its look on every visit. A stack that doesn't fit the rest of a shelf goes back to standing. The books still missing to reach the yearly goal are dashed slots, and the one being read already holds its place, in amber.

## Engineering decisions

- **One file, no framework.** The page has to load inside a Claude artifact, so there is no build and no dependency besides the web fonts.
- **Derived, never stored.** The database keeps only the books and the yearly goals. Counts, records, streaks of an author and "it's been a while" are computed from the list on each change.
- **AI where typing hurts.** On claude.ai, the app asks Claude to identify a half-typed title (author, genre and language come filled in) and to suggest what to read next. Suggestions already on the shelf are filtered out in code, not only in the prompt.
- **A thin seam for the platform.** The app talks to `window.claude`. In this repository, [`app/demo.js`](app/demo.js) fulfils the same contract with `localStorage`, so the app code is the one that runs live, minus a small table that fixes the lettering of a few authors. The AI features are off here, and the app hides their buttons.
- **A showcase that refuses to leak.** The script that updates this repository compares every text file with the real log and stops if it finds a single title from it.

## Identity

The visual line is called "Paper and ink": warm paper, one ink blue for every action, amber only for the book being read. The name comes from Flourish and Blotts, the bookshop in Harry Potter, and the mark is a **b** made of a book spine and an ink blot.

## Get your own

To use it for real, with your data kept in your Claude account, paste this request into [Claude Code](https://claude.com/claude-code). Your account needs artifacts. The app is in Portuguese.

```text
I want my own empty copy of the Blotts app.

1. Download https://raw.githubusercontent.com/gmcosta94/blotts-public/main/app/index.html and read the whole file.
2. Delete only the two lines that load livros.js and demo.js. They are the demo.
3. Create a new private artifact from that file, titled Blotts.
4. Declare the capabilities the app uses on the artifact: {"db": {"rules": [{"path": "", "read": "view", "write": "owner"}]}, "sample": {}}
   The database keeps the books and the goals, and only I write to it. "sample" lets the app ask Claude for suggestions.
5. Give me the link.
```

The app opens empty, and only you can see it. Title lookup and reading suggestions work in that copy and count against your account's usage. Insights show up after the first book.

## Just try it

[Open the demo](https://gmcosta94.github.io/blotts-public/app/): nothing to install, no account needed. Or run it on your computer:

```bash
python3 -m http.server 8000 --directory app
```

Open `http://localhost:8000`. What you change stays in your browser. To draw another bookcase, change the seed in `scripts/sortear_livros.py` and run it.

```
app/index.html   the app
app/demo.js      the local stand-in for the Claude platform
app/livros.js    the random bookcase (generated)
logo/            the mark, in SVG and PNG
scripts/         the random draw
```

Built with [Claude Code](https://claude.com/claude-code): I define the product and review what goes in; the agent implements and tests.
