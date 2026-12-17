# Graph Report - Quantum-Controller  (2026-12-18)

## Corpus Check
- 102 files · ~37,917 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)

## Summary
- 1242 nodes · 2411 edges · 76 communities (37 shown, 39 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 147 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `e25f36ac`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_timetagger_page.py
- DcPanel
- FocusPanel
- test_signal_tab.py
- pytest
- raster.py
- TRANSFER view ("Sent vs received")
- LoopbackPanel
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- .__init__
- Instrument
- DeviceSession
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- SimulatedDaq
- test_stop.py
- microscope.py
- instruments.py
- app.py
- MyDaq
- test_mydaq_page.py
- test_style.py
- test_app.py
- ZStage
- show_error
- Microscope
- settings.py
- compare.py
- Ui_LampPanel
- README.md
- tests/conftest.py
- mydaq.py
- signal_tab.py
- ScopeSession
- .__init__
- Worker
- pyside6_qtgui
- d_a_sync.py
- GridPosition
- .write
- show_error
- sine_ao0.py
- ScopePanel
- LiveComparison
- ImagingPage
- qtbase.py
- os
- test_startup_needs_the_hub
- load_config
- make_application
- tab.py
- .read_ai
- ConnectPanel
- .__init__
- Relay
- live_counts.py
- DeviceWidgetsPanel
- _sweep
- .__init__
- loopback_panel.py

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `MyDaq` - 24 edges
4. `make_application()` - 23 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `DcPanel` - 17 edges
8. `SimulatedDaq` - 17 edges
9. `Worker` - 17 edges
10. `ScopePanel` - 17 edges

## Surprising Connections (you probably didn't know these)
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `9. Much of the core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `9. Much of the core logic has no direct tests` --references--> `_Aligner`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (76 total, 39 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.18
Nodes (14): connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+6 more)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (19): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, connect(), page() (+11 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.07
Nodes (13): ChannelPanel, SignalTab, Ui_ChannelPanel, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window() (+5 more)

### Community 6 - "pytest"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "raster.py"
Cohesion: 0.15
Nodes (9): parse_args(), show_error(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "numpy"
Cohesion: 0.18
Nodes (9): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise() (+1 more)

### Community 11 - "ZStage"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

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
Cohesion: 0.20
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 19 - "ConnectPanel"
Cohesion: 0.13
Nodes (3): DevicePanel, MydaqPage, Ui_DevicePanel

### Community 21 - "Instrument"
Cohesion: 0.10
Nodes (5): Instrument, Lamp, PerfectFocus, TE2000Hub, UniblitzShutter

### Community 22 - "DeviceSession"
Cohesion: 0.05
Nodes (26): DeviceSession, _Aligner, _find_start(), open_device(), _valid_correlation(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid (+18 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (7): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (4): range_text(), set_choices(), FocusPanel, set_status()

### Community 27 - "SimulatedDaq"
Cohesion: 0.15
Nodes (6): _check_ao(), _check_waveform(), SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 28 - "test_stop.py"
Cohesion: 0.15
Nodes (4): Stopped, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.18
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.18
Nodes (5): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice

### Community 36 - "test_app.py"
Cohesion: 0.07
Nodes (16): App, _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration() (+8 more)

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 45 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 47 - "signal_tab.py"
Cohesion: 0.11
Nodes (6): plot_ao_outputs(), plot_beam_path(), closest_option(), make_signal(), signal_options(), Micro-Manager drivers

### Community 49 - ".__init__"
Cohesion: 0.06
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 52 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 54 - ".write"
Cohesion: 0.16
Nodes (4): _describe(), job(), failed(), show_error()

### Community 60 - "qtbase.py"
Cohesion: 0.10
Nodes (3): PlotCanvas, PlotWidget, print_colors()

### Community 63 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 64 - "make_application"
Cohesion: 0.19
Nodes (6): make_application(), tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_write_panels_disabled_while_disconnected()

### Community 65 - "tab.py"
Cohesion: 0.19
Nodes (5): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

### Community 67 - "ConnectPanel"
Cohesion: 0.11
Nodes (7): ConnectPanel, done(), failed(), done(), failed(), TimeTaggerPage, Ui_TimeTaggerPage

### Community 75 - "loopback_panel.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 495 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `tab.py`, `ConnectPanel`, `test_app.py`, `test_signal_tab.py`, `pyside6_qtwidgets`, `DeviceWidgetsPanel`, `mydaq.py`, `signal_tab.py`, `.__init__`, `ConnectPanel`, `ConnectPanel`, `ImagingPage`, `qtbase.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_timetagger_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0611764705882353 - nodes in this community are weakly interconnected._
- **Why does `Worker` connect `Worker` to `tab.py`, `.wait`, `ScopeSession`, `DeviceSession`, `TaggerSession`, `qtbase.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07358156028368794 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `make_application`, `tab.py`, `Relay`, `.__init__`, `Worker`, `.write`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._