# Graph Report - Quantum-Controller  (2026-12-15)

## Corpus Check
- 49 files · ~21,515 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .ini 1)

## Summary
- 629 nodes · 1153 edges · 29 communities (21 shown, 8 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 59 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `76572c1a`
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
- Instrument
- Word Doc Generator
- Graphify Usage Rules
- tests
- microscope/tab.py
- instruments.py
- ZStage
- Microscope
- ConnectPanel
- load_config
- microscope.py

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
- `_sweep()` --uses--> `MyDaq`  [INFERRED]
  tests/hardware/analog/conftest.py → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (29 total, 8 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.08
Nodes (11): MyDaq, daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary() (+3 more)

### Community 1 - "Loopback Analysis & Raster"
Cohesion: 0.07
Nodes (18): work(), analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), _analyze_sine() (+10 more)

### Community 2 - "DcPanel"
Cohesion: 0.22
Nodes (3): DcPanel, _descendants(), _range_text()

### Community 3 - "Recording Alignment & Session"
Cohesion: 0.09
Nodes (7): _Aligner, _check_ao(), _check_waveform(), _find_start(), open_device(), SimulatedDaq, _valid_correlation()

### Community 4 - "App"
Cohesion: 0.06
Nodes (12): App, ChannelPanel, plot_ao_outputs(), plot_beam_path(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError (+4 more)

### Community 5 - "LoopbackPanel"
Cohesion: 0.05
Nodes (8): LoopbackPanel, GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 6 - "Digital Input Test Rig"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "ScopeSession"
Cohesion: 0.09
Nodes (5): _describe(), ScopeSession, job(), failed(), show_error()

### Community 8 - "Sent-vs-Received View Plan"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "DevicePanel"
Cohesion: 0.08
Nodes (4): DevicePanel, DeviceSession, OutputTestTab, list_devices()

### Community 10 - "Pytest Hardware Selection"
Cohesion: 0.23
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 11 - "Instrument"
Cohesion: 0.12
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 18 - "tests"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+26 more)

### Community 19 - "microscope/tab.py"
Cohesion: 0.08
Nodes (10): descendants(), now_label(), range_text(), ScopePanel, FocusPanel, LampPanel, PropertiesPanel, ShutterPanel (+2 more)

### Community 20 - "instruments.py"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 21 - "ZStage"
Cohesion: 0.17
Nodes (3): Focus, PFSOffset, ZStage

### Community 23 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 24 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 29 - "microscope.py"
Cohesion: 0.16
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 249 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `microscope/tab.py`, `ConnectPanel`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MyDaq` (e.g. with `Loopback` and `_sweep()`) actually correct?**
  _`MyDaq` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MyDaq` be split into smaller, more focused modules?**
  _Cohesion score 0.08416389811738649 - nodes in this community are weakly interconnected._
- **Why does `LiveComparison` connect `LoopbackPanel` to `Sent-vs-Received View Plan`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `LoopbackPanel` (e.g. with `GridPosition` and `LiveComparison`) actually correct?**
  _`LoopbackPanel` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `Loopback Analysis & Raster` be split into smaller, more focused modules?**
  _Cohesion score 0.0673758865248227 - nodes in this community are weakly interconnected._