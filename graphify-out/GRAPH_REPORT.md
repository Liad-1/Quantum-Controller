# Graph Report - Quantum-Controller  (2026-12-10)

## Corpus Check
- 46 files · ~19,968 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .ini 1)

## Summary
- 586 nodes · 1108 edges · 26 communities (19 shown, 7 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 58 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `171e163a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- Loopback Analysis & Raster
- DcPanel
- Recording Alignment & Session
- App
- LoopbackPanel
- Digital Input Test Rig
- ScopeSession
- Sent-vs-Received View Plan
- DevicePanel
- Pytest Hardware Selection
- microscope.py
- Word Doc Generator
- Graphify Usage Rules
- DeviceSession
- microscope/tab.py
- .apply
- analog/conftest.py
- ConnectPanel
- SimulatedDaq
- open_microscope

## God Nodes (most connected - your core abstractions)
1. `MyDaq` - 21 edges
2. `Instrument` - 20 edges
3. `ScopeSession` - 19 edges
4. `LoopbackPanel` - 18 edges
5. `ScopePanel` - 17 edges
6. `DcPanel` - 17 edges
7. `get_scan()` - 14 edges
8. `FocusPanel` - 13 edges
9. `ZStage` - 13 edges
10. `LiveComparison` - 13 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `Loopback` --uses--> `MyDaq`  [INFERRED]
  tests/hardware/analog/conftest.py → app/hardware/mydaq.py
- `main()` --calls--> `App`  [EXTRACTED]
  main.py → app/gui/app.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (26 total, 7 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.17
Nodes (3): MyDaq, _sweep(), test_noise()

### Community 1 - "Loopback Analysis & Raster"
Cohesion: 0.07
Nodes (19): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), check_scan_fits(), generate_raster_waveform() (+11 more)

### Community 2 - "DcPanel"
Cohesion: 0.22
Nodes (3): DcPanel, _descendants(), _range_text()

### Community 3 - "Recording Alignment & Session"
Cohesion: 0.15
Nodes (4): _Aligner, _find_start(), open_device(), _valid_correlation()

### Community 4 - "App"
Cohesion: 0.11
Nodes (5): App, ChannelPanel, closest_option(), make_signal(), signal_options()

### Community 5 - "LoopbackPanel"
Cohesion: 0.06
Nodes (9): LoopbackPanel, work(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short() (+1 more)

### Community 6 - "Digital Input Test Rig"
Cohesion: 0.07
Nodes (17): main(), ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary() (+9 more)

### Community 7 - "ScopeSession"
Cohesion: 0.09
Nodes (5): _describe(), ScopeSession, job(), failed(), show_error()

### Community 8 - "Sent-vs-Received View Plan"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "DevicePanel"
Cohesion: 0.08
Nodes (5): DevicePanel, OutputTestTab, list_devices(), plot_ao_outputs(), plot_beam_path()

### Community 10 - "Pytest Hardware Selection"
Cohesion: 0.23
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 11 - "microscope.py"
Cohesion: 0.05
Nodes (14): connect(), FilterBlock, Focus, Instrument, Lamp, Nosepiece, OpticalPath, PerfectFocus (+6 more)

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 19 - "microscope/tab.py"
Cohesion: 0.08
Nodes (10): descendants(), now_label(), range_text(), ScopePanel, FocusPanel, LampPanel, PropertiesPanel, ShutterPanel (+2 more)

### Community 22 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 23 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 25 - "SimulatedDaq"
Cohesion: 0.19
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 29 - "open_microscope"
Cohesion: 0.09
Nodes (12): _check_config(), find_mm(), load_config(), attempt(), fail(), initialize_all(), Microscope, new_core() (+4 more)

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 223 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `microscope/tab.py`, `ConnectPanel`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MyDaq` (e.g. with `Loopback` and `_sweep()`) actually correct?**
  _`MyDaq` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Loopback Analysis & Raster` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Why does `LiveComparison` connect `LoopbackPanel` to `Sent-vs-Received View Plan`, `Loopback Analysis & Raster`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `LoopbackPanel` (e.g. with `GridPosition` and `LiveComparison`) actually correct?**
  _`LoopbackPanel` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Recording Alignment & Session` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._