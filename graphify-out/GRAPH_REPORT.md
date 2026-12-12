# Graph Report - Quantum-Controller  (2026-12-12)

## Corpus Check
- 67 files · ~25,329 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .ui 12, (none) 1, .ini 1)

## Summary
- 811 nodes · 1578 edges · 48 communities (26 shown, 22 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 99 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `8579767c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- app.py
- DcPanel
- mydaq.py
- test_app.py
- GridPosition
- Digital Input Test Rig
- ScopeSession
- Sent-vs-Received View Plan
- DevicePanel
- build_ui.py
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- test_output_test.py
- set_status
- _check_ao
- Instrument
- analog/conftest.py
- ConnectPanel
- microscope/tab.py
- SimulatedDaq
- LoopbackPanel
- numpy
- PropertiesPanel
- microscope.py
- instruments.py
- FocusPanel
- DeviceWidgetsPanel
- loopback.py
- compare.py
- Worker
- LiveComparison
- ScopePanel
- Microscope
- .__init__
- load_config
- LampPanel
- README.md
- DeviceSession
- _Aligner
- .zero

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 27 edges
2. `LoopbackPanel` - 21 edges
3. `MyDaq` - 20 edges
4. `Instrument` - 20 edges
5. `ScopePanel` - 17 edges
6. `set_status()` - 17 edges
7. `DcPanel` - 16 edges
8. `FocusPanel` - 16 edges
9. `App` - 15 edges
10. `PropertiesPanel` - 15 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_write_panels_disabled_while_disconnected()` --uses--> `PropertiesPanel`  [INFERRED]
  tests/gui/test_microscope_tab.py → app/gui/microscope/properties_panel.py
- `test_write_panels_disabled_while_disconnected()` --uses--> `FocusPanel`  [INFERRED]
  tests/gui/test_microscope_tab.py → app/gui/microscope/focus_panel.py
- `test_write_panels_disabled_while_disconnected()` --uses--> `LampPanel`  [INFERRED]
  tests/gui/test_microscope_tab.py → app/gui/microscope/lamp_panel.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (48 total, 22 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.20
Nodes (3): _check_waveform(), MyDaq, daq()

### Community 1 - "app.py"
Cohesion: 0.06
Nodes (10): PlotWidget, show_error(), Ui_MainWindow, Ui_OutputTestTab, plot_ao_outputs(), check_scan_fits(), generate_raster_waveform(), get_scan() (+2 more)

### Community 2 - "DcPanel"
Cohesion: 0.19
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_app.py"
Cohesion: 0.06
Nodes (14): App, ChannelPanel, Ui_ChannelPanel, closest_option(), make_signal(), signal_options(), _manual_signal_with_amplitude(), _radio() (+6 more)

### Community 6 - "Digital Input Test Rig"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 7 - "ScopeSession"
Cohesion: 0.06
Nodes (11): make_application(), ScopeSession, failed(), show_error(), Relay, tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread() (+3 more)

### Community 8 - "Sent-vs-Received View Plan"
Cohesion: 0.13
Nodes (15): plot_beam_path(), Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view) (+7 more)

### Community 9 - "DevicePanel"
Cohesion: 0.19
Nodes (3): DevicePanel, Ui_DevicePanel, list_devices()

### Community 10 - "build_ui.py"
Cohesion: 0.15
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 11 - "ZStage"
Cohesion: 0.10
Nodes (5): _describe(), job(), Focus, PFSOffset, ZStage

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+26 more)

### Community 18 - "test_output_test.py"
Cohesion: 0.15
Nodes (11): OutputTestTab, connect_simulated(), small_signal(), tab(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_disconnect(), test_grid_view_follows_dc_output() (+3 more)

### Community 19 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "analog/conftest.py"
Cohesion: 0.15
Nodes (8): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 23 - "ConnectPanel"
Cohesion: 0.21
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "microscope/tab.py"
Cohesion: 0.17
Nodes (7): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 27 - "numpy"
Cohesion: 0.23
Nodes (7): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform()

### Community 29 - "microscope.py"
Cohesion: 0.14
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 34 - "loopback.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 35 - "compare.py"
Cohesion: 0.24
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 41 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 46 - "_Aligner"
Cohesion: 0.22
Nodes (3): _Aligner, _find_start(), _valid_correlation()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 320 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `microscope/tab.py`, `Worker`, `microscope.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.059076682316118935 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `app.py`, `DeviceWidgetsPanel`, `test_app.py`, `DevicePanel`, `ConnectPanel`, `microscope/tab.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `LoopbackPanel` (e.g. with `Worker` and `Ui_LoopbackPanel`) actually correct?**
  _`LoopbackPanel` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06386066763425254 - nodes in this community are weakly interconnected._