# Second brain for my projects

One small card for every project I build, kept in this repo forever.

I often delete project folders from my Mac to free up disk space, and clone them back from GitHub later. Each time, I (or an AI assistant) had to read the whole codebase again to remember what it was, how it works and where I stopped. This tool fixes that: it reads each project **once**, writes a short card about it, and keeps the cards here. The folder can be gone; the memory stays.

> **Second brain** (plain meaning): a notebook outside your head that remembers things for you, so your real brain can stay free.

## What you get

- **A card per project** (a markdown file) with: what it is, the stack, how to run it, status, TODOs found in the code, related projects, and a ready-made prompt to resume work.
- **A code map per project**: every important file with a one-line summary, the functions and classes inside it, and which files it imports. An AI reads the map, then opens only the one or two files it needs.
- **Grouped by type** in folders, like shelves: `extensions/`, `mac-apps/`, `ai-and-rag/`, `web-apps/`, `data-and-finance/`, and more.
- **A real Obsidian vault**: open `vault/` in [Obsidian](https://obsidian.md) and you get linked notes, tags, a home page and a coloured graph view (one colour per type). Hub notes for every type, technology and topic pull related projects together.
- **A knowledge graph** (`vault/knowledge-graph.json` and `vault/GRAPH_REPORT.md`): projects, technologies, topics and files as dots, with labelled lines between them, and groups of projects that belong together.
- **AI-ready context**: `vault/CONTEXT.md` (every project in one page, about 3,000 tokens), `vault/AI_GUIDE.md` (tells any AI how to read the brain), and an **MCP server** so Claude, Cursor and other AI apps can ask the brain directly.
- **Smart search**: ranked keyword search over cards and code, plus meaning-based search if you run Ollama.
- **A visual map**: `vault/graph.html`. Double-click it. Click a dot to see the card and copy a resume prompt.
- **A "My notes" part in every card** that the tool never overwrites. Write your decisions and ideas there.
- **It never forgets a deleted project.** A card is tied to the project's GitHub address, not to its folder. Delete the folder, clone it back anywhere under any name, and it reconnects to its old card and notes.

## How much it saves

Measured on 71 of my GitHub projects (`python3 -m brain bench`):

| What the AI reads | Tokens |
|---|---|
| All the code of all 71 projects | about 3,380,000 |
| The brain context (card + code map) for all 71 | about 41,000 (82x less) |
| One line per project for all 71 (`CONTEXT.md`) | about 2,900 |

For one big project like `klip-cut`: about 403,000 tokens of code, or about 1,300 tokens of brain context.

> **Token** (plain meaning): the unit AI models read and charge for. Roughly 4 characters of text. Fewer tokens means cheaper, faster answers and more room for the actual work.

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
| `python3 -m brain context pluck` | Print the compact AI package for one project: short card + code map. Paste it into any AI. |
| `python3 -m brain files payment webhook` | Find files across all projects by name, summary and function names. |
| `python3 -m brain query fastapi` | Walk the knowledge graph from a project, technology or topic. |
| `python3 -m brain export` | Rewrite the Obsidian notes, context files and knowledge graph. |
| `python3 -m brain bench` | Show how many tokens the brain saves. |
| `python3 -m brain watch --every 10` | Keep the brain up to date: re-index every 10 minutes while it runs. |
| `python3 -m brain mcp` | Run the MCP server (AI apps start it for you; see below). |
| `python3 -m brain schedule` | Write a weekly auto-refresh job (every Sunday 11:00). It prints the one command that turns it on. |

## Give the brain to any AI

There are three ways, from simplest to best:

1. **Paste.** `python3 -m brain context pluck | pbcopy`, then paste into any chat. For everything at once, paste `vault/CONTEXT.md`.
2. **Point it at the folder.** Open `vault/` in Claude Code, Cursor or Codex. They read `CLAUDE.md` / `AGENTS.md`, which point to `AI_GUIDE.md`: card first, code map second, real code last.
3. **Connect the MCP server.** The AI then calls tools like `search_projects`, `get_context`, `get_code_map`, `get_file_summary`, `find_by_stack` and `query_graph` and gets short answers.

> **MCP** (Model Context Protocol, plain meaning): a standard plug for AI apps. Like a USB port: any app that has the port can use any device that has the plug. This repo is the device.

Claude Code:

```bash
claude mcp add second-brain -- python3 ~/second-brain/mcp_server.py
```

Claude Desktop or Cursor (in their MCP settings JSON; use your own home folder path):

```json
{
  "mcpServers": {
    "second-brain": { "command": "python3", "args": ["/Users/you/second-brain/mcp_server.py"] }
  }
}
```

The server only reads the vault. It never changes files and never touches the network.

## Search that understands meaning (optional)

Search always works with **BM25**, a ranking formula used by search engines.

> **BM25** (plain meaning): a word that is rare across all projects but common in one project is a strong clue, so it counts more. Common words count little.

If you install [Ollama](https://ollama.com) (a free app that runs AI models on your own Mac) and run `ollama pull nomic-embed-text`, search also uses **embeddings**, so "crawler" finds your "scraper" project.

> **Embedding** (plain meaning): turning text into a list of numbers so that texts with similar meaning get similar numbers, like putting similar books on nearby shelves.

Everything stays on your Mac. Without Ollama, the brain simply uses keyword search.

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

## Keep it up to date

- `python3 -m brain watch` re-indexes every few minutes while it runs (unchanged projects cost nothing).
- `python3 -m brain schedule` sets up a weekly refresh on macOS that also commits and pushes the vault.
- New projects in your project folders are picked up automatically on the next run.

## How it works (short)

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full picture.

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
- `brain/codemap.py`: the code map (files, summaries, functions, imports).
- `brain/kgraph.py`: the knowledge graph, communities and graph report.
- `brain/publish.py`: Obsidian notes, hubs, context files and the AI guide.
- `brain/search.py` and `brain/embeddings.py`: BM25 and optional meaning search.
- `brain/mcp.py`: the MCP server.
- `brain/graph.py`: builds the map page (one file, works offline).

## Tests

```bash
python3 -m unittest discover tests
```

## Ideas for next versions

- Add the Notion study notes (DesignGurus, system design) as notes in the vault.
- A small menu bar app that shows the map and search.
