# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 90 files · ~30,866 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 1)
- WARNING: 23 of 115 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1044 nodes · 2026 edges · 58 communities (31 shown, 27 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 119 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `28e174fc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- device_widgets_panel.py
- DcPanel
- SimulatedTagger
- test_signal_tab.py
- digital/conftest.py
- FocusPanel
- compare.py
- show_error
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- tab.py
- Instrument
- PlotWidget
- ConnectPanel
- mydaq.py
- test_imaging.py
- TaggerSession
- SimulatedDaq
- set_status
- microscope.py
- instruments.py
- make_application
- ScopePanel
- test_mydaq_page.py
- SettingsPanel
- MicroscopeTab
- Worker
- Microscope
- TitlePage
- .apply
- README.md
- LoopbackPanel
- _Aligner
- TimeTaggerPage
- ScopeSession
- .write
- mydaq/session.py
- DeviceSession
- load_config
- test_app.py
- TimeTaggerDevice
- test_timetagger_page.py
- timetagger.py
- TitlePage

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 27 edges
2. `make_application()` - 22 edges
3. `set_status()` - 21 edges
4. `MyDaq` - 20 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `ScopePanel` - 17 edges
8. `DcPanel` - 16 edges
9. `Worker` - 16 edges
10. `LoopbackPanel` - 16 edges

## Surprising Connections (you probably didn't know these)
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `test_no_simulated_tagger_in_normal_mode()` --calls--> `make_application()`  [EXTRACTED]
  tests/gui/test_timetagger_page.py → app/gui/app.py
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_debug_option()` --calls--> `parse_args()`  [EXTRACTED]
  tests/gui/test_app.py → app/gui/app.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (58 total, 27 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.17
Nodes (3): MyDaq, _sweep(), test_noise()

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "SimulatedTagger"
Cohesion: 0.18
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 4 - "test_signal_tab.py"
Cohesion: 0.05
Nodes (17): ChannelPanel, SignalTab, Ui_ChannelPanel, Ui_SignalTab, plot_ao_outputs(), plot_beam_path(), closest_option(), make_signal() (+9 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 8 - "compare.py"
Cohesion: 0.06
Nodes (21): GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title(), Difference Graph (removed) (+13 more)

### Community 9 - "show_error"
Cohesion: 0.26
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 10 - "numpy"
Cohesion: 0.05
Nodes (28): analyze(), ChannelResult, clarity_word(), LoopbackResult, run_loopback(), _analyze_sine(), test_channel_counts(), test_channels_independent() (+20 more)

### Community 11 - "ZStage"
Cohesion: 0.14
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

### Community 19 - "ConnectPanel"
Cohesion: 0.07
Nodes (9): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel (+1 more)

### Community 20 - "tab.py"
Cohesion: 0.21
Nodes (6): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), Ui_MicroscopeTab

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 23 - "ConnectPanel"
Cohesion: 0.21
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "mydaq.py"
Cohesion: 0.13
Nodes (6): daq(), dc_sweep(), device(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "test_imaging.py"
Cohesion: 0.23
Nodes (10): connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output(), test_loopback_run_shows_results(), test_panels_disabled_until_connected() (+2 more)

### Community 27 - "SimulatedDaq"
Cohesion: 0.19
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 28 - "set_status"
Cohesion: 0.22
Nodes (4): range_text(), set_choices(), LampPanel, set_status()

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "instruments.py"
Cohesion: 0.12
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 32 - "make_application"
Cohesion: 0.19
Nodes (5): make_application(), tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors()

### Community 42 - ".apply"
Cohesion: 0.29
Nodes (3): loop(), Loopback, test_zero()

### Community 45 - "LoopbackPanel"
Cohesion: 0.07
Nodes (6): LoopbackPanel, _timer(), ImagingPage, Ui_ImagingPage, Ui_LoopbackPanel, format_table()

### Community 46 - "_Aligner"
Cohesion: 0.22
Nodes (3): _Aligner, _find_start(), _valid_correlation()

### Community 53 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 54 - "test_app.py"
Cohesion: 0.08
Nodes (18): App, parse_args(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), _choices() (+10 more)

### Community 56 - "test_timetagger_page.py"
Cohesion: 0.15
Nodes (9): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_no_simulated_tagger_in_normal_mode(), test_settings_are_per_channel() (+1 more)

### Community 58 - "timetagger.py"
Cohesion: 0.27
Nodes (4): _check_trigger(), _library(), list_taggers(), open_tagger()

### Community 61 - "TitlePage"
Cohesion: 0.19
Nodes (3): SelectorTab, Ui_MainWindow, Ui_SelectorTab

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 408 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `device_widgets_panel.py`, `test_signal_tab.py`, `pyside6_qtwidgets`, `FocusPanel`, `LoopbackPanel`, `ConnectPanel`, `tab.py`, `ConnectPanel`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05311676909569798 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `make_application`, `MicroscopeTab`, `.run`, `Worker`, `.write`, `tab.py`, `TaggerSession`, `microscope.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.1455026455026455 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `show_error` to `DcPanel`, `SettingsPanel`, `test_signal_tab.py`, `pyside6_qtwidgets`, `Worker`, `LoopbackPanel`, `.write`, `test_app.py`, `microscope.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._