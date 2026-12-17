# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 70 files · ~26,652 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: .ui 12, .pyi 4, (none) 1)

## Summary
- 834 nodes · 1624 edges · 55 communities (29 shown, 26 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 103 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `12cb539f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- app.py
- DcPanel
- sine_ao0.py
- test_app.py
- app.py
- digital/conftest.py
- test_microscope_tab.py
- Sent-vs-Received View Plan
- pyside6_qtwidgets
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
- qtbase.py
- Worker
- d_a_sync.py
- ScopePanel
- Microscope
- .write
- microscope/session.py
- LampPanel
- README.md
- GridPosition
- _Aligner
- compare.py
- ScopeSession
- LiveComparison
- Relay
- .__init__
- .wait
- load_config

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 27 edges
2. `LoopbackPanel` - 22 edges
3. `MyDaq` - 20 edges
4. `Instrument` - 20 edges
5. `ScopePanel` - 17 edges
6. `DcPanel` - 17 edges
7. `set_status()` - 17 edges
8. `FocusPanel` - 16 edges
9. `PropertiesPanel` - 15 edges
10. `DevicePanel` - 15 edges

## Surprising Connections (you probably didn't know these)
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_write_panels_disabled_while_disconnected()` --uses--> `FocusPanel`  [INFERRED]
  tests/gui/test_microscope_tab.py → app/gui/microscope/focus_panel.py
- `test_write_panels_disabled_while_disconnected()` --uses--> `LampPanel`  [INFERRED]
  tests/gui/test_microscope_tab.py → app/gui/microscope/lamp_panel.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (55 total, 26 thin omitted)

### Community 1 - "app.py"
Cohesion: 0.18
Nodes (4): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError

### Community 2 - "DcPanel"
Cohesion: 0.19
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_app.py"
Cohesion: 0.08
Nodes (11): App, ChannelPanel, Ui_ChannelPanel, _manual_signal_with_amplitude(), _radio(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_invalid_number_shows_error_on_enter() (+3 more)

### Community 5 - "app.py"
Cohesion: 0.13
Nodes (5): plot_ao_outputs(), plot_beam_path(), closest_option(), make_signal(), signal_options()

### Community 6 - "digital/conftest.py"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 7 - "test_microscope_tab.py"
Cohesion: 0.20
Nodes (4): tab(), test_connect_failure_is_reported(), test_session_run_reports_errors(), test_write_panels_disabled_while_disconnected()

### Community 8 - "Sent-vs-Received View Plan"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "pyside6_qtwidgets"
Cohesion: 0.05
Nodes (8): DevicePanel, DeviceSession, OutputTestTab, PlotWidget, Ui_DevicePanel, Ui_MainWindow, Ui_OutputTestTab, list_devices()

### Community 10 - "build_ui.py"
Cohesion: 0.11
Nodes (7): main(), build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 11 - "ZStage"
Cohesion: 0.10
Nodes (3): Focus, PFSOffset, ZStage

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
Cohesion: 0.18
Nodes (10): connect_simulated(), small_signal(), tab(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_disconnect(), test_grid_view_follows_dc_output(), test_loopback_run_shows_results() (+2 more)

### Community 19 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 20 - "_check_ao"
Cohesion: 0.14
Nodes (5): _check_ao(), loop(), Loopback, test_noise(), test_zero()

### Community 21 - "Instrument"
Cohesion: 0.15
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "analog/conftest.py"
Cohesion: 0.16
Nodes (7): daq(), dc_sweep(), device(), low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 23 - "ConnectPanel"
Cohesion: 0.21
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "microscope/tab.py"
Cohesion: 0.17
Nodes (7): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 27 - "numpy"
Cohesion: 0.18
Nodes (8): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform()

### Community 29 - "microscope.py"
Cohesion: 0.16
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 34 - "loopback.py"
Cohesion: 0.17
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 35 - "qtbase.py"
Cohesion: 0.21
Nodes (3): make_application(), show_error(), main()

### Community 37 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 46 - "_Aligner"
Cohesion: 0.16
Nodes (4): _Aligner, _find_start(), open_device(), _valid_correlation()

### Community 47 - "compare.py"
Cohesion: 0.24
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 53 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 331 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `Worker`, `test_microscope_tab.py`, `.write`, `microscope/session.py`, `Relay`, `.wait`, `microscope/tab.py`, `microscope.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07777777777777778 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `DeviceWidgetsPanel`, `qtbase.py`, `test_app.py`, `app.py`, `pyside6_qtwidgets`, `ConnectPanel`, `microscope/tab.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `LoopbackPanel` (e.g. with `Worker` and `Ui_LoopbackPanel`) actually correct?**
  _`LoopbackPanel` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13157894736842105 - nodes in this community are weakly interconnected._