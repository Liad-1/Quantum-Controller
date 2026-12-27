## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## docs/architecture.md and docs/workflows.md

docs/architecture.md draws the package overview, the module dependencies (from the real `import` statements in main.py and app/) as Mermaid diagrams. docs/workflows.md draws the build, test and release flow and what the app does while it runs: start-up port scan, general loop, measurement branches, exit and threads over time.

Rules:
- After every change in this repo, before calling the work done, check both docs against the change and update them in the same change wherever they no longer match. docs/architecture.md goes out of date when you:
  - add, remove, rename or move a module, package or entry point;
  - add or remove an import between modules in main.py or app/ (solid arrow for real use, dotted for constants, exceptions or types only, as its legend says);
  - add or remove an external SDK, device or driver file (drivers/micromanager);
  - add or move a file in the user data folder (settings.toml, log.txt).
- docs/workflows.md goes out of date when you:
  - change the build, test or release setup: .github/workflows, .github/actions, .github/dependabot.yml, tools/ scripts and hooks, tools/QuantumController.spec, requirements files;
  - change the start-up or port scan (app/app.py, app/gui/startup.py, auto_loader.py, loading_screen.py), a repeating timer, a background job (Worker) or what waits for it, a scan mode or measurement, or what closing the app does.
- Read the actual imports before drawing an arrow; do not draw one from memory or from the graph alone.
- Keep the docs' existing conventions: the modules architecture.md says it leaves out stay left out, and labels stay short.
- In your final message, say either what you changed in the two docs or that you checked them and they still match.
