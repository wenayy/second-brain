# Second brain for my projects

One small card for every project I build, kept in this repo forever.

I often delete project folders from my Mac to free up disk space, and clone them back from GitHub later. Each time, I (or an AI assistant) had to read the whole codebase again to remember what it was, how it works and where I stopped. This tool fixes that: it reads each project **once**, writes a short card about it, and keeps the cards here. The folder can be gone; the memory stays.

> **Second brain** (plain meaning): a notebook outside your head that remembers things for you, so your real brain can stay free.

## What you get

- **A card per project** (a markdown file) with: what it is, the stack, the main files, how to run it, status, TODOs found in the code, related projects, and a ready-made prompt to resume work.
- **Grouped by type** in folders, like shelves: `extensions/`, `mac-apps/`, `ai-and-rag/`, `web-apps/`, `data-and-finance/`, and more.
- **Links between projects** that belong together (versions of the same idea, projects that mention each other, same topic such as X/Twitter or video clips, same stack).
- **A visual map**: `vault/graph.html`. Double-click it. Each dot is a project, colour = type, lines = links. Click a dot to open its card.
- **Works in Obsidian too**: open the `vault/` folder as an Obsidian vault and the `[[links]]` become clickable, with Obsidian's own graph view.
- **A "My notes" part in every card** that the tool never overwrites. Write your decisions and ideas there.

## Quick start (on your Mac)

You need Python 3.9 or newer (macOS already has `python3`). Nothing to install.

```bash
git clone https://github.com/wenayy/second-brain.git ~/second-brain
cd ~/second-brain
python3 -m brain index ~/Developer      # use the folder where your projects live
open vault/graph.html
```

The first run reads every project. Later runs only touch projects that changed, so they are fast and free.

Then save the new cards to GitHub:

```bash
git add vault && git commit -m "Index projects" && git push
```

## Better summaries with Claude (optional)

Without an API key, cards are built from each project's README, manifest files (`package.json`, `requirements.txt`, `manifest.json`, `Package.swift`…), folder layout and git history. That costs nothing.

With a key, Claude writes a clearer summary, the architecture, decisions and next steps:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
python3 -m brain index ~/Developer --force   # --force rewrites cards that already exist
```

Only the README text, manifest data, file names and TODO lines are sent. Secret files are never read.

## Commands

| Command | What it does |
|---|---|
| `python3 -m brain index [folders]` | Scan folders and write or refresh cards. With no folder, it uses `roots` in `brain.config.json`. |
| `python3 -m brain seed-github wenayy` | Make cards for **all** your GitHub repos, even ones not on this Mac (clones each one for a moment into a temp folder, then deletes it). Uses the `gh` CLI if you have it, so private repos are included. |
| `python3 -m brain search caching redis` | Find projects by words. |
| `python3 -m brain show pluck` | Print a card. |
| `python3 -m brain resume pluck` | Print a prompt + the card to paste into Claude to continue the project. |
| `python3 -m brain restore pluck` | Clone a deleted project back from GitHub. |
| `python3 -m brain status` | Which projects are on this Mac, and which only live in the brain. |
| `python3 -m brain graph` | Rebuild the map. |
| `python3 -m brain schedule` | Write a weekly auto-refresh job (every Sunday 11:00). It prints the one command that turns it on. |

## How it saves tokens

Each card stores a **fingerprint** (a short code computed from the project's content).

> **Fingerprint** (plain meaning): like a person's fingerprint, it is unique to the content. Same content, same fingerprint.

For git projects the fingerprint comes from the latest commit, not from file dates. So when you delete a folder and clone it again from GitHub, the fingerprint is the same and the project is **not** summarised again. Only real changes (new commits or edited files) trigger a refresh.

## What it never reads

- Secret files: `.env`, `*.pem`, `*.key`, files with `secret` or `credential` in the name, databases.
- Heavy or generated folders: `node_modules`, `venv`, `build`, `dist`, `.next`, `DerivedData`, `Pods`…
- Private Mac folders: `Photos`, `Pictures`, `Music`, `Movies`, `Downloads`, `Library`.
- Anything that looks like an API key inside text is replaced with `[redacted]`.

You can change all of this in `brain.config.json`.

## Settings: `brain.config.json`

```json
{
  "roots": ["~/Developer", "~/Projects", "~/Documents/GitHub"],
  "vault": "vault",
  "max_depth": 3,
  "model": "claude-haiku-5-5",
  "use_ai": true
}
```

- `roots`: folders to scan. Missing folders are skipped.
- `max_depth`: how many folder levels to look into to find projects.
- `model`: the Claude model used when an API key is set.

## How it works (short)

```
your folders ──► scanner ──► extract facts ──► classify type ──► summary ──► card.md
                 (find         (README, stack,    (extension,      (Claude or
                  projects)     git, TODOs)        mac app, AI…)    README only)
                                                                       │
                                     vault/README.md ◄── links ◄───────┘
                                     vault/brain.json      │
                                     vault/graph.html ◄────┘
```

- `brain/scanner.py`: finds projects (a folder with `.git` or a manifest) and makes fingerprints.
- `brain/extract.py`: reads the README, manifests, languages, git info and TODOs.
- `brain/classify.py`: puts each project on a shelf (type).
- `brain/summarize.py`: the Claude summary, with the no-key fallback.
- `brain/cards.py`: writes cards and keeps your notes safe.
- `brain/links.py`: finds related projects.
- `brain/graph.py`: builds the map page (one file, works offline).

## Tests

```bash
python3 -m unittest discover tests
```

## Ideas for next versions

- Add the Notion study notes (DesignGurus, system design) as cards, so you can ask "what did my notes say about caching?".
- Ask questions across all cards with Claude ("which of my projects used websockets?").
- A small menu bar app that shows the map and search.
