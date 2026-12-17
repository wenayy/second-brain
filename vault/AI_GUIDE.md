# How to use this second brain (for AI assistants)

You are reading Vinay's second brain: one card per project, plus code maps
and a knowledge graph. It exists so you can understand his projects
**without reading their code**, which saves tokens and time.

Follow this order and stop as soon as you have enough:

1. `CONTEXT.md`: one line per project. Find the project(s) that matter.
2. The project's card (path is in `brain.json` under `card`): what it is,
   stack, how to run it, next steps, related projects and **My notes**
   (Vinay's own words; trust them over generated text).
3. `code/<project>.md`: the code map. Every important file with a one-line
   summary, its functions and classes, and which files it imports.
   Pick the one or two files you need from here.
4. Only now open real source files, and only those.

Other files:

- `STACK.md`: which projects use which technology.
- `GRAPH_REPORT.md` and `knowledge-graph.json`: groups of related projects,
  hub technologies and surprising connections. Lines marked EXTRACTED were
  read from files; INFERRED ones were worked out and may be wrong.
- A project may be deleted from the Mac and still have a card (the card's
  `path` folder is missing). The card still tells you what it was. To bring
  the code back: `python3 -m brain restore <project>`.

If an MCP server called `second-brain` is connected, prefer its tools
(`search_projects`, `get_project_card`, `get_code_map`, `get_context`,
`query_graph`): they return the same information in fewer tokens.

When you learn something important about a project (a decision, a gotcha),
suggest adding it under **My notes** in its card, so the next AI knows too.
