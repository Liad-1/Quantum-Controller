# Graph Report - Quantum-Controller  (2026-12-10)

## Corpus Check
- 46 files · ~19,722 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 2 file(s) not represented in the graph (top: (none) 1, .ini 1)

## Summary
- 598 nodes · 1126 edges · 32 communities (23 shown, 9 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 59 edges (avg confidence: 0.88)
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
- app.py
- LoopbackPanel
- Digital Input Test Rig
- ScopeSession
- Sent-vs-Received View Plan
- DevicePanel
- Pytest Hardware Selection
- Instrument
- Word Doc Generator
- Graphify Usage Rules
- microscope.py
- microscope/tab.py
- .write
- SimulatedCore
- analog/conftest.py
- ConnectPanel
- ZStage
- SimulatedDaq
- StateDevice
- MicroscopeTab
- microscope/session.py
- Microscope
- descendants

## God Nodes (most connected - your core abstractions)
1. `SimulatedCore` - 22 edges
2. `MyDaq` - 21 edges
3. `Instrument` - 20 edges
4. `ScopeSession` - 19 edges
5. `LoopbackPanel` - 18 edges
6. `ScopePanel` - 17 edges
7. `DcPanel` - 17 edges
8. `get_scan()` - 14 edges
9. `MicroscopeTab` - 13 edges
10. `ZStage` - 13 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `Loopback` --uses--> `MyDaq`  [INFERRED]
  tests/hardware/analog/conftest.py → app/hardware/mydaq.py
- `daq()` --calls--> `MyDaq`  [EXTRACTED]
  tests/hardware/analog/conftest.py → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (32 total, 9 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.17
Nodes (3): MyDaq, _sweep(), test_noise()

### Community 1 - "Loopback Analysis & Raster"
Cohesion: 0.09
Nodes (16): work(), analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), _analyze_sine() (+8 more)

### Community 2 - "DcPanel"
Cohesion: 0.22
Nodes (3): DcPanel, _descendants(), _range_text()

### Community 3 - "Recording Alignment & Session"
Cohesion: 0.15
Nodes (4): _Aligner, _find_start(), open_device(), _valid_correlation()

### Community 4 - "app.py"
Cohesion: 0.06
Nodes (12): App, ChannelPanel, plot_ao_outputs(), plot_beam_path(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError (+4 more)

### Community 5 - "LoopbackPanel"
Cohesion: 0.05
Nodes (8): LoopbackPanel, GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 6 - "Digital Input Test Rig"
Cohesion: 0.06
Nodes (20): find_mm(), start_mm(), main(), ao_source(), AOSource, device(), di_all(), falling_thresholds() (+12 more)

### Community 7 - "ScopeSession"
Cohesion: 0.11
Nodes (3): ScopeSession, failed(), show_error()

### Community 8 - "Sent-vs-Received View Plan"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "DevicePanel"
Cohesion: 0.09
Nodes (4): DevicePanel, DeviceSession, OutputTestTab, list_devices()

### Community 10 - "Pytest Hardware Selection"
Cohesion: 0.23
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 11 - "Instrument"
Cohesion: 0.13
Nodes (3): Instrument, Lamp, PerfectFocus

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 18 - "microscope.py"
Cohesion: 0.15
Nodes (6): connect(), _prop(), SerialPort, _sim_devices(), TE2000Hub, UniblitzShutter

### Community 19 - "microscope/tab.py"
Cohesion: 0.21
Nodes (4): now_label(), range_text(), ScopePanel, LampPanel

### Community 22 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 23 - "ConnectPanel"
Cohesion: 0.18
Nodes (4): ConnectPanel, failed(), done(), failed()

### Community 24 - "ZStage"
Cohesion: 0.17
Nodes (3): Focus, PFSOffset, ZStage

### Community 25 - "SimulatedDaq"
Cohesion: 0.19
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 26 - "StateDevice"
Cohesion: 0.14
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 27 - "MicroscopeTab"
Cohesion: 0.24
Nodes (3): PropertiesPanel, ShutterPanel, MicroscopeTab

### Community 28 - "microscope/session.py"
Cohesion: 0.24
Nodes (3): _describe(), job(), open_microscope()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 227 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MicroscopeTab` connect `MicroscopeTab` to `app.py`, `ScopeSession`, `microscope/tab.py`, `.write`, `ConnectPanel`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MyDaq` (e.g. with `Loopback` and `_sweep()`) actually correct?**
  _`MyDaq` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Loopback Analysis & Raster` be split into smaller, more focused modules?**
  _Cohesion score 0.09047619047619047 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `MicroscopeTab`, `microscope/tab.py`, `microscope/session.py`, `ConnectPanel`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Should `Recording Alignment & Session` be split into smaller, more focused modules?**
  _Cohesion score 0.14705882352941177 - nodes in this community are weakly interconnected._
- **Why does `SimulatedCore` connect `SimulatedCore` to `microscope.py`, `microscope/session.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._