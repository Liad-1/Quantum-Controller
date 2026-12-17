# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 94 files · ~33,392 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 24 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 1)

## Summary
- 1113 nodes · 2144 edges · 67 communities (37 shown, 30 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 121 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `dbfaa456`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- device_widgets_panel.py
- DcPanel
- SimulatedTagger
- test_signal_tab.py
- pytest
- FocusPanel
- TRANSFER view ("Sent vs received")
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- tab.py
- Instrument
- .__init__
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- SimulatedDaq
- ScopePanel
- microscope.py
- instruments.py
- app.py
- test_imaging.py
- test_mydaq_page.py
- test_style.py
- test_app.py
- mydaq.py
- SettingsPanel
- Microscope
- build_ui.py
- App
- LampPanel
- README.md
- loopback_panel.py
- _Aligner
- PlotWidget
- ScopeSession
- signal_tab.py
- GridPosition
- DeviceSession
- d_a_sync.py
- raster.py
- TimeTaggerDevice
- test_timetagger_page.py
- ._update_scan_status
- timetagger.py
- compare.py
- test_simulated_instruments_only_with_debug
- LiveComparison
- load_config
- Relay
- live_counts.py
- test_startup_check_reports_every_device

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `make_application()` - 23 edges
4. `MyDaq` - 20 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `ScopePanel` - 17 edges
8. `DcPanel` - 16 edges
9. `LoopbackPanel` - 16 edges
10. `Worker` - 16 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_debug_option()` --calls--> `parse_args()`  [EXTRACTED]
  tests/gui/test_app.py → app/gui/app.py
- `main()` --calls--> `App`  [EXTRACTED]
  main.py → app/gui/app.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (67 total, 30 thin omitted)

### Community 2 - "DcPanel"
Cohesion: 0.19
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "SimulatedTagger"
Cohesion: 0.18
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 4 - "test_signal_tab.py"
Cohesion: 0.07
Nodes (14): ChannelPanel, SignalTab, Ui_ChannelPanel, closest_option(), make_signal(), signal_options(), _manual_signal_with_amplitude(), _radio() (+6 more)

### Community 6 - "pytest"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "numpy"
Cohesion: 0.11
Nodes (15): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), _analyze_sine(), test_channel_counts() (+7 more)

### Community 11 - "ZStage"
Cohesion: 0.17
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

### Community 18 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 19 - "ConnectPanel"
Cohesion: 0.08
Nodes (9): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel (+1 more)

### Community 20 - "tab.py"
Cohesion: 0.14
Nodes (7): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 21 - "Instrument"
Cohesion: 0.11
Nodes (5): Instrument, Lamp, PerfectFocus, SerialPort, UniblitzShutter

### Community 22 - ".__init__"
Cohesion: 0.07
Nodes (5): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_SelectorTab

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.12
Nodes (9): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), _sweep() (+1 more)

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 27 - "SimulatedDaq"
Cohesion: 0.19
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "instruments.py"
Cohesion: 0.13
Nodes (5): FilterBlock, Nosepiece, OpticalPath, StateDevice, TE2000Hub

### Community 32 - "app.py"
Cohesion: 0.14
Nodes (3): apply_style(), make_palette(), Ui_MainWindow

### Community 33 - "test_imaging.py"
Cohesion: 0.23
Nodes (10): connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output(), test_loopback_run_shows_results(), test_panels_disabled_until_connected() (+2 more)

### Community 34 - "test_mydaq_page.py"
Cohesion: 0.13
Nodes (6): make_application(), tab(), page(), real_page(), page(), test_no_simulated_tagger_in_normal_mode()

### Community 36 - "test_app.py"
Cohesion: 0.13
Nodes (9): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration(), test_debug_option(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+1 more)

### Community 40 - "build_ui.py"
Cohesion: 0.27
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 41 - "App"
Cohesion: 0.29
Nodes (4): App, make_window(), make(), two_roles()

### Community 45 - "loopback_panel.py"
Cohesion: 0.06
Nodes (6): LoopbackPanel, _timer(), ImagingPage, Worker, Ui_ImagingPage, Ui_LoopbackPanel

### Community 46 - "_Aligner"
Cohesion: 0.15
Nodes (4): _Aligner, _find_start(), open_device(), _valid_correlation()

### Community 47 - "PlotWidget"
Cohesion: 0.07
Nodes (8): PlotCanvas, PlotWidget, print_colors(), CountsPanel, TimeTaggerPage, Ui_CountsPanel, Ui_SignalTab, Ui_TimeTaggerPage

### Community 48 - "ScopeSession"
Cohesion: 0.06
Nodes (8): ScopeSession, failed(), show_error(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback(), test_startup_needs_the_hub()

### Community 52 - "d_a_sync.py"
Cohesion: 0.20
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 54 - "raster.py"
Cohesion: 0.12
Nodes (7): parse_args(), show_error(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main()

### Community 56 - "test_timetagger_page.py"
Cohesion: 0.20
Nodes (7): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_settings_are_per_channel(), test_shutdown_while_connecting_frees_the_tagger()

### Community 58 - "timetagger.py"
Cohesion: 0.27
Nodes (4): _check_trigger(), _library(), list_taggers(), open_tagger()

### Community 59 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 63 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 443 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `device_widgets_panel.py`, `test_signal_tab.py`, `pyside6_qtwidgets`, `config.py`, `loopback_panel.py`, `signal_tab.py`, `ConnectPanel`, `tab.py`, `.__init__`, `ConnectPanel`, `._update_scan_status`, `qtbase.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06938775510204082 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `raster.py` to `DcPanel`, `test_signal_tab.py`, `pyside6_qtwidgets`, `SettingsPanel`, `loopback_panel.py`, `PlotWidget`, `ScopeSession`, `signal_tab.py`, `qtbase.py`, `microscope.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.053185271770894216 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `Relay`, `loopback_panel.py`, `tab.py`, `microscope.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._