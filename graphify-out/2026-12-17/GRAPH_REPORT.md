# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 91 files · ~32,038 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 1)

## Summary
- 1083 nodes · 2081 edges · 55 communities (34 shown, 21 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 120 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `68251407`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- device_widgets_panel.py
- DcPanel
- SimulatedTagger
- test_signal_tab.py
- pyside6_qtwidgets
- pytest
- FocusPanel
- compare.py
- .__init__
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- tab.py
- Instrument
- TitlePage
- ConnectPanel
- TaggerSession
- set_status
- microscope.py
- instruments.py
- app.py
- ScopePanel
- test_mydaq_page.py
- test_app.py
- mydaq.py
- Microscope
- build_ui.py
- loopback.py
- README.md
- LoopbackPanel
- _Aligner
- TimeTaggerPage
- ScopeSession
- test_imaging.py
- d_a_sync.py
- raster.py
- TimeTaggerDevice
- test_timetagger_page.py
- DeviceCheck
- timetagger.py
- signal_tab.py
- SelectorTab
- LampPanel
- Relay
- os

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `make_application()` - 22 edges
4. `MyDaq` - 20 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `ScopePanel` - 17 edges
8. `DcPanel` - 16 edges
9. `LoopbackPanel` - 16 edges
10. `Worker` - 16 edges

## Surprising Connections (you probably didn't know these)
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `make_window()` --calls--> `App`  [EXTRACTED]
  tests/gui/test_app.py → app/gui/app.py
- `make()` --calls--> `App`  [EXTRACTED]
  tests/gui/test_app.py → app/gui/app.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (55 total, 21 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.06
Nodes (14): _check_ao(), _check_waveform(), MyDaq, SimulatedDaq, daq(), dc_sweep(), device(), loop() (+6 more)

### Community 2 - "DcPanel"
Cohesion: 0.19
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 4 - "test_signal_tab.py"
Cohesion: 0.09
Nodes (11): ChannelPanel, SignalTab, Ui_ChannelPanel, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape() (+3 more)

### Community 5 - "pyside6_qtwidgets"
Cohesion: 0.05
Nodes (8): PlotWidget, show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_SignalTab, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 6 - "pytest"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 8 - "compare.py"
Cohesion: 0.06
Nodes (21): GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title(), Difference Graph (removed) (+13 more)

### Community 10 - "numpy"
Cohesion: 0.20
Nodes (8): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise(), test_sine_waveform()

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

### Community 19 - "ConnectPanel"
Cohesion: 0.08
Nodes (8): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel

### Community 20 - "tab.py"
Cohesion: 0.14
Nodes (7): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 28 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (11): _check_config(), connect(), find_mm(), load_config(), attempt(), fail(), initialize_all(), new_core() (+3 more)

### Community 30 - "instruments.py"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 32 - "app.py"
Cohesion: 0.15
Nodes (5): App, parse_args(), _role_names(), main(), test_debug_option()

### Community 34 - "test_mydaq_page.py"
Cohesion: 0.13
Nodes (7): make_application(), make_window(), make(), tab(), page(), real_page(), test_no_simulated_tagger_in_normal_mode()

### Community 36 - "test_app.py"
Cohesion: 0.11
Nodes (10): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument(), test_simulated_instruments_only_with_debug() (+2 more)

### Community 37 - "mydaq.py"
Cohesion: 0.20
Nodes (3): list_devices(), main(), main()

### Community 40 - "build_ui.py"
Cohesion: 0.15
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 42 - "loopback.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 45 - "LoopbackPanel"
Cohesion: 0.06
Nodes (6): LoopbackPanel, _timer(), ImagingPage, Worker, Ui_ImagingPage, Ui_LoopbackPanel

### Community 46 - "_Aligner"
Cohesion: 0.22
Nodes (3): _Aligner, _find_start(), _valid_correlation()

### Community 48 - "ScopeSession"
Cohesion: 0.06
Nodes (8): ScopeSession, failed(), show_error(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback(), test_startup_needs_the_hub()

### Community 51 - "test_imaging.py"
Cohesion: 0.09
Nodes (12): DeviceSession, open_device(), connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output() (+4 more)

### Community 52 - "d_a_sync.py"
Cohesion: 0.20
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 54 - "raster.py"
Cohesion: 0.15
Nodes (5): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, test_configured_scan_loopback()

### Community 56 - "test_timetagger_page.py"
Cohesion: 0.17
Nodes (8): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_settings_are_per_channel(), test_shutdown_while_connecting_frees_the_tagger()

### Community 58 - "timetagger.py"
Cohesion: 0.22
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 60 - "signal_tab.py"
Cohesion: 0.13
Nodes (5): plot_ao_outputs(), plot_beam_path(), closest_option(), make_signal(), signal_options()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 431 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `device_widgets_panel.py`, `test_signal_tab.py`, `pyside6_qtwidgets`, `.__init__`, `LoopbackPanel`, `ConnectPanel`, `tab.py`, `ConnectPanel`, `signal_tab.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MyDaq` be split into smaller, more focused modules?**
  _Cohesion score 0.05902980713033314 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `pyside6_qtwidgets` to `app.py`, `DcPanel`, `test_signal_tab.py`, `LoopbackPanel`, `ScopeSession`, `raster.py`, `signal_tab.py`, `microscope.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0859465737514518 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `Relay`, `LoopbackPanel`, `tab.py`, `microscope.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._