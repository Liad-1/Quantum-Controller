# Graph Report - Quantum-Controller  (2026-12-18)

## Corpus Check
- 107 files · ~40,764 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 29 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)
- WARNING: 29 of 142 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1290 nodes · 2477 edges · 78 communities (41 shown, 37 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 151 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `ca7cd529`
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
- .__init__
- tests
- PropertiesPanel
- ConnectPanel
- d_a_sync.py
- Instrument
- DeviceSession
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- instruments.py
- SimulatedDaq
- app.py
- MyDaq
- get_scan
- test_style.py
- test_app.py
- ZStage
- show_error
- Microscope
- settings.py
- compare.py
- .__init__
- README.md
- load_config
- mydaq.py
- channel_panel.py
- ScopeSession
- timetagger.py
- Worker
- make_application
- .write
- GridPosition
- .read_ai
- show_error
- LampPanel
- ScopePanel
- LiveComparison
- timetagger/page.py
- ImagingPage
- PlotWidget
- plot_beam_path
- make_application
- device_widgets_panel.py
- .wait
- test_main.py
- device_widgets_panel.py
- test_session_run_reports_errors
- loopback_panel.py
- _Aligner
- .__init__
- PlotCanvas

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `MyDaq` - 25 edges
3. `set_status()` - 25 edges
4. `make_application()` - 23 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `DcPanel` - 17 edges
8. `SimulatedDaq` - 17 edges
9. `Worker` - 17 edges
10. `ScopePanel` - 17 edges

## Surprising Connections (you probably didn't know these)
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (78 total, 37 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.09
Nodes (17): connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+9 more)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (17): _bins(), _check_trigger(), SimulatedTagger, TimeTaggerDevice, connect(), page(), test_auto_connect_opens_a_found_tagger_only(), fake_open() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.08
Nodes (12): ChannelPanel, SignalTab, Ui_ChannelPanel, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape() (+4 more)

### Community 6 - "pytest"
Cohesion: 0.06
Nodes (22): missing_requirements(), _nidaqmx_problem(), ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig (+14 more)

### Community 7 - "raster.py"
Cohesion: 0.19
Nodes (3): show_error(), Micro-Manager drivers, main()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "numpy"
Cohesion: 0.20
Nodes (7): plot_ao_outputs(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_zero()

### Community 11 - "ZStage"
Cohesion: 0.08
Nodes (12): Focus, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors() (+4 more)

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
Cohesion: 0.17
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 19 - "ConnectPanel"
Cohesion: 0.08
Nodes (9): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel (+1 more)

### Community 20 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "DeviceSession"
Cohesion: 0.07
Nodes (21): DeviceSession, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, 1. The microscope's configuration file is missing (+13 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 27 - "build"
Cohesion: 0.07
Nodes (27): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+19 more)

### Community 28 - "test_stop.py"
Cohesion: 0.14
Nodes (4): Stopped, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.14
Nodes (8): _describe(), job(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.14
Nodes (7): connect(), FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 31 - "SimulatedDaq"
Cohesion: 0.17
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 33 - "MyDaq"
Cohesion: 0.13
Nodes (3): MyDaq, daq(), _sweep()

### Community 34 - "get_scan"
Cohesion: 0.22
Nodes (6): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, test_each_axis_stays_on_its_own_output(), test_unknown_direction_is_refused()

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (17): App, parse_args(), _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down() (+9 more)

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 45 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 46 - "mydaq.py"
Cohesion: 0.19
Nodes (4): _check_ao(), _check_waveform(), DeviceLost, open_device()

### Community 47 - "channel_panel.py"
Cohesion: 0.24
Nodes (3): closest_option(), make_signal(), signal_options()

### Community 49 - "timetagger.py"
Cohesion: 0.27
Nodes (3): _library(), list_taggers(), open_tagger()

### Community 51 - "make_application"
Cohesion: 0.21
Nodes (3): make_application(), page(), real_page()

### Community 54 - ".read_ai"
Cohesion: 0.25
Nodes (3): _analyze_sine(), test_noise(), test_sine_waveform()

### Community 64 - "make_application"
Cohesion: 0.15
Nodes (5): tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_startup_needs_the_hub(), test_write_panels_disabled_while_disconnected()

### Community 71 - "device_widgets_panel.py"
Cohesion: 0.23
Nodes (6): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

### Community 75 - "loopback_panel.py"
Cohesion: 0.17
Nodes (7): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), test_configured_scan_loopback()

### Community 76 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 83 - ".__init__"
Cohesion: 0.06
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 519 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **37 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `show_error()` connect `raster.py` to `DcPanel`, `test_signal_tab.py`, `show_error`, `LoopbackPanel`, `Worker`, `.write`, `PlotCanvas`, `show_error`, `microscope.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08858858858858859 - nodes in this community are weakly interconnected._
- **Should `test_timetagger_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0647342995169082 - nodes in this community are weakly interconnected._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08139534883720931 - nodes in this community are weakly interconnected._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.05513784461152882 - nodes in this community are weakly interconnected._