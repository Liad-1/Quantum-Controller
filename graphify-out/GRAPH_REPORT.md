# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 102 files · ~36,891 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)

## Summary
- 1223 nodes · 2384 edges · 69 communities (40 shown, 29 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 147 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `18a4b2c6`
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
- MyDaq
- set_status
- TaggerSession
- pytest
- test_stop.py
- microscope.py
- instruments.py
- app.py
- SimulatedTagger
- test_mydaq_page.py
- test_style.py
- test_app.py
- TimeTaggerDevice
- show_error
- Microscope
- settings.py
- compare.py
- Ui_LampPanel
- README.md
- channel_panel.py
- mydaq.py
- signal_tab.py
- ScopeSession
- .__init__
- timetagger.py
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
- App
- test_startup_needs_the_hub
- load_config
- make_application
- tab.py
- .__init__
- live_counts.py
- loopback_panel.py

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `MyDaq` - 23 edges
4. `make_application()` - 23 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `LoopbackPanel` - 18 edges
8. `ScopePanel` - 17 edges
9. `Worker` - 17 edges
10. `SimulatedDaq` - 16 edges

## Surprising Connections (you probably didn't know these)
- `3. The app does not recover cleanly from a myDAQ failure` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `4. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `5. The core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `5. The core logic has no direct tests` --references--> `_find_start()`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `5. The core logic has no direct tests` --references--> `_Aligner`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (69 total, 29 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.18
Nodes (14): connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+6 more)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.16
Nodes (10): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_missing_library_is_explained(), test_no_simulated_tagger_in_normal_mode() (+2 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.08
Nodes (12): ChannelPanel, SignalTab, Ui_ChannelPanel, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape() (+4 more)

### Community 6 - "pytest"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "raster.py"
Cohesion: 0.14
Nodes (9): parse_args(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers, main(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "LoopbackPanel"
Cohesion: 0.06
Nodes (15): LoopbackPanel, _timer(), Worker, Ui_LoopbackPanel, 1. Focus has no limit set in the app, 2. Pull requests into `master` merge themselves, 3. The app does not recover cleanly from a myDAQ failure, 4. Hardware calls can freeze the window (+7 more)

### Community 10 - "numpy"
Cohesion: 0.18
Nodes (9): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise() (+1 more)

### Community 11 - "ZStage"
Cohesion: 0.10
Nodes (7): Focus, PFSOffset, ZStage, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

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

### Community 21 - "Instrument"
Cohesion: 0.12
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "MyDaq"
Cohesion: 0.08
Nodes (11): MyDaq, daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary() (+3 more)

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 27 - "pytest"
Cohesion: 0.08
Nodes (13): _check_ao(), _check_waveform(), SimulatedDaq, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish() (+5 more)

### Community 28 - "test_stop.py"
Cohesion: 0.14
Nodes (4): Stopped, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.15
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.12
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 33 - "SimulatedTagger"
Cohesion: 0.19
Nodes (4): _check_trigger(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (12): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration(), test_debug_option(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+4 more)

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 45 - "channel_panel.py"
Cohesion: 0.22
Nodes (3): closest_option(), make_signal(), signal_options()

### Community 46 - "mydaq.py"
Cohesion: 0.17
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 5. The core logic has no direct tests, 6. No automated test covers the real microscope, Testing

### Community 47 - "signal_tab.py"
Cohesion: 0.14
Nodes (4): PlotWidget, Ui_SignalTab, plot_ao_outputs(), plot_beam_path()

### Community 49 - ".__init__"
Cohesion: 0.06
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 50 - "timetagger.py"
Cohesion: 0.24
Nodes (4): _bins(), _library(), list_taggers(), open_tagger()

### Community 52 - "d_a_sync.py"
Cohesion: 0.20
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 54 - ".write"
Cohesion: 0.16
Nodes (4): _describe(), job(), failed(), show_error()

### Community 55 - "show_error"
Cohesion: 0.21
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 61 - "App"
Cohesion: 0.25
Nodes (4): App, _role_names(), make_window(), make()

### Community 63 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 64 - "make_application"
Cohesion: 0.19
Nodes (6): make_application(), tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_write_panels_disabled_while_disconnected()

### Community 65 - "tab.py"
Cohesion: 0.20
Nodes (6): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

### Community 75 - "loopback_panel.py"
Cohesion: 0.17
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 483 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `tab.py`, `test_signal_tab.py`, `pyside6_qtwidgets`, `signal_tab.py`, `.__init__`, `ConnectPanel`, `ConnectPanel`, `ImagingPage`, `qtbase.py`, `App`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08139534883720931 - nodes in this community are weakly interconnected._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.14193548387096774 - nodes in this community are weakly interconnected._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.07948717948717948 - nodes in this community are weakly interconnected._
- **Should `raster.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14153846153846153 - nodes in this community are weakly interconnected._