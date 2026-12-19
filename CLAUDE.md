## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## docs/architecture.md

docs/architecture.md draws the package overview, the module dependencies (from the real `import` statements in main.py and app/) and the build, test and release flow as Mermaid diagrams.

Rules:
- After every change in this repo, before calling the work done, check docs/architecture.md against the change and update it in the same change wherever it no longer matches. It goes out of date when you:
  - add, remove, rename or move a module, package or entry point;
  - add or remove an import between modules in main.py or app/ (solid arrow for real use, dotted for constants, exceptions or types only, as its legend says);
  - add or remove an external SDK, device or driver file (drivers/micromanager);
  - change the build, test or release setup: .github/workflows, .github/actions, .github/dependabot.yml, tools/ scripts and hooks, tools/QuantumController.spec, requirements files;
  - add or move a file in the user data folder (settings.toml, log.txt).
- Read the actual imports before drawing an arrow; do not draw one from memory or from the graph alone.
- Keep the doc's existing conventions: the modules it says it leaves out stay left out, and labels stay short.
- In your final message, say either what you changed in docs/architecture.md or that you checked it and it still matches.
