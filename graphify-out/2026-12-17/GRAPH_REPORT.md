# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 101 files · ~36,399 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)

## Summary
- 1205 nodes · 2348 edges · 79 communities (38 shown, 41 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 142 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `18a4b2c6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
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
- pytest
- Known problems
- microscope.py
- instruments.py
- app.py
- SimulatedDaq
- test_mydaq_page.py
- test_style.py
- test_app.py
- settings.py
- show_error
- Microscope
- test_settings.py
- compare.py
- Ui_LampPanel
- README.md
- build_ui.py
- _Aligner
- signal_tab.py
- ScopeSession
- .__init__
- timetagger/page.py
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
- Worker
- load_config
- test_microscope_tab.py
- tab.py
- mydaq.py
- TimeTaggerPage
- Relay
- make_application
- live_counts.py
- SettingsError
- Ui_LoopbackPanel
- loopback_panel.py
- .apply

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `make_application()` - 23 edges
4. `MyDaq` - 21 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `DcPanel` - 17 edges
8. `ScopePanel` - 17 edges
9. `Worker` - 17 edges
10. `SimulatedDaq` - 16 edges

## Surprising Connections (you probably didn't know these)
- `4. The app does not recover cleanly from a myDAQ failure` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `6. The core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `6. The core logic has no direct tests` --references--> `_Aligner`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `6. The core logic has no direct tests` --references--> `_find_start()`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (79 total, 41 thin omitted)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (18): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, connect(), page() (+10 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.07
Nodes (15): ChannelPanel, SignalTab, Ui_ChannelPanel, closest_option(), make_signal(), signal_options(), _manual_signal_with_amplitude(), _radio() (+7 more)

### Community 6 - "pytest"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "raster.py"
Cohesion: 0.19
Nodes (7): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), test_each_axis_stays_on_its_own_output(), test_unknown_direction_is_refused()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "numpy"
Cohesion: 0.18
Nodes (9): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise() (+1 more)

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

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 27 - "pytest"
Cohesion: 0.06
Nodes (24): Focus, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors() (+16 more)

### Community 28 - "Known problems"
Cohesion: 0.17
Nodes (12): 1. Focus has no limit set in the app, 2. Pull requests into `master` merge themselves, 3. A running signal can't be stopped, 4. The app does not recover cleanly from a myDAQ failure, 5. Hardware calls can freeze the window, 8. Scan settings are not checked when running from source, 9. `requirements.txt` mixes app, test and graphify packages, Fix first (+4 more)

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (8): _describe(), job(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.14
Nodes (7): connect(), FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 33 - "SimulatedDaq"
Cohesion: 0.18
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (17): App, parse_args(), _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down() (+9 more)

### Community 37 - "settings.py"
Cohesion: 0.21
Nodes (7): _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), start_log()

### Community 40 - "test_settings.py"
Cohesion: 0.14
Nodes (10): apply_settings(), read_settings(), template(), defaults(), test_app_requirements_match_the_full_ones(), test_first_start_writes_a_file_that_changes_nothing(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console() (+2 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 45 - "build_ui.py"
Cohesion: 0.27
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 46 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 6. The core logic has no direct tests, 7. No automated test covers the real microscope, Testing

### Community 47 - "signal_tab.py"
Cohesion: 0.13
Nodes (3): Ui_SignalTab, plot_ao_outputs(), plot_beam_path()

### Community 48 - "ScopeSession"
Cohesion: 0.18
Nodes (3): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_wait_abandons_the_callback()

### Community 49 - ".__init__"
Cohesion: 0.06
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 52 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 55 - "show_error"
Cohesion: 0.23
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 63 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 64 - "test_microscope_tab.py"
Cohesion: 0.17
Nodes (4): test_connect_failure_is_reported(), test_jog_is_relative(), test_startup_needs_the_hub(), test_write_panels_disabled_while_disconnected()

### Community 65 - "tab.py"
Cohesion: 0.20
Nodes (6): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

### Community 66 - "mydaq.py"
Cohesion: 0.28
Nodes (3): _check_ao(), _check_waveform(), open_device()

### Community 69 - "make_application"
Cohesion: 0.29
Nodes (4): make_application(), tab(), test_session_run_reports_errors(), test_no_simulated_tagger_in_normal_mode()

### Community 75 - "loopback_panel.py"
Cohesion: 0.16
Nodes (7): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), Micro-Manager drivers

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 473 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `tab.py`, `test_app.py`, `pyside6_qtwidgets`, `test_signal_tab.py`, `signal_tab.py`, `.__init__`, `ConnectPanel`, `ConnectPanel`, `ImagingPage`, `qtbase.py`, `loopback_panel.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_timetagger_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06285714285714286 - nodes in this community are weakly interconnected._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06636500754147813 - nodes in this community are weakly interconnected._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.07948717948717948 - nodes in this community are weakly interconnected._
- **Should `tests` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._