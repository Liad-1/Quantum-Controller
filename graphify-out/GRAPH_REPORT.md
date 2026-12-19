# Graph Report - Quantum-Controller  (2026-12-20)

## Corpus Check
- 117 files · ~47,022 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 31 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 3)

## Summary
- 1531 nodes · 2857 edges · 97 communities (52 shown, 45 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 154 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `84b29e21`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_timetagger_page.py
- DcPanel
- FocusPanel
- test_signal_tab.py
- digital/conftest.py
- TRANSFER view ("Sent vs received")
- LoopbackPanel
- numpy
- FakeCore
- Word Doc Generator
- Graphify Usage Rules
- Ui_LoopbackPanel
- tests
- DevicePropertyTable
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
- StateDevice
- SimulatedDaq
- app.py
- MyDaq
- get_scan
- test_style.py
- test_app.py
- ZStage
- PlotWidget
- Microscope
- settings.py
- compare.py
- ShuttersWidget
- README.md
- load_config
- _sweep
- signals.py
- ScopeSession
- PropertyWidget
- Worker
- make_application
- .write
- GridPosition
- test_requirements.py
- show_error
- QWidget
- test_mm_widgets.py
- LiveComparison
- test_mydaq_di.py
- Known problems
- steps
- updates
- plot_beam_path
- make_application
- MicroscopeTab
- .wait
- tests/conftest.py
- time
- live_counts.py
- tab.py
- gui/conftest.py
- loopback_panel.py
- _Aligner
- LabeledSlider
- pull_request_template.md
- _timer
- BoolCheckBox
- ChoiceComboBox
- Any
- .__init__
- create_inner_property_widget
- .read_ai
- StringLineEdit
- ReadOnlyLabel
- Robustness
- TE2000Hub
- PPropValueWidget
- Fix first
- test_main.py
- open_device

## God Nodes (most connected - your core abstractions)
1. `PropertyWidget` - 27 edges
2. `DevicePropertyTable` - 26 edges
3. `make_application()` - 26 edges
4. `MyDaq` - 25 edges
5. `set_status()` - 25 edges
6. `ScopeSession` - 24 edges
7. `Instrument` - 20 edges
8. `show_error()` - 20 edges
9. `ShuttersWidget` - 19 edges
10. `DcPanel` - 17 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (97 total, 45 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.18
Nodes (14): connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+6 more)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (19): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, connect(), page() (+11 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "FocusPanel"
Cohesion: 0.14
Nodes (3): ScopePanel, FocusPanel, Ui_FocusPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.08
Nodes (13): ChannelPanel, SignalTab, Ui_ChannelPanel, closest_option(), _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window() (+5 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.14
Nodes (9): ao_source(), AOSource, device(), di_all(), falling_thresholds(), pytest_terminal_summary(), rig(), rising_thresholds() (+1 more)

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.23
Nodes (11): Difference Graph (removed), LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), TIME view ("Over time"), Transfer Plot Title (gain/offset/noise), TRANSFER view ("Sent vs received") (+3 more)

### Community 10 - "numpy"
Cohesion: 0.13
Nodes (11): plot_ao_outputs(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range() (+3 more)

### Community 11 - "FakeCore"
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
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 18 - "DevicePropertyTable"
Cohesion: 0.06
Nodes (5): DevicePropertyTable, _apply_theme(), PropertiesPanel, Ui_PropertiesPanel, test_property_table_lists_every_property_with_icons()

### Community 19 - "ConnectPanel"
Cohesion: 0.08
Nodes (9): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel (+1 more)

### Community 20 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.17
Nodes (5): range_text(), set_choices(), LampPanel, set_status(), Ui_LampPanel

### Community 26 - "TaggerSession"
Cohesion: 0.12
Nodes (3): Relay, TaggerSession, open_tagger()

### Community 27 - "build"
Cohesion: 0.07
Nodes (27): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+19 more)

### Community 28 - "test_stop.py"
Cohesion: 0.14
Nodes (4): Stopped, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.14
Nodes (8): _describe(), job(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "StateDevice"
Cohesion: 0.18
Nodes (5): connect(), FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 31 - "SimulatedDaq"
Cohesion: 0.17
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 32 - "app.py"
Cohesion: 0.11
Nodes (3): DevicesTab, apply_style(), make_palette()

### Community 34 - "get_scan"
Cohesion: 0.12
Nodes (9): show_error(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers, main(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (17): App, parse_args(), _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down() (+9 more)

### Community 38 - "PlotWidget"
Cohesion: 0.06
Nodes (10): ImagingPage, PlotCanvas, PlotWidget, print_colors(), TimeTaggerPage, SettingsPanel, Ui_ImagingPage, Ui_SignalTab (+2 more)

### Community 40 - "settings.py"
Cohesion: 0.07
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 42 - "ShuttersWidget"
Cohesion: 0.11
Nodes (5): device_icon(), icon(), ShuttersWidget, test_every_icon_file_draws(), test_shutter_widget_opens_and_closes()

### Community 45 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 54 - "test_requirements.py"
Cohesion: 0.18
Nodes (6): missing_requirements(), _nidaqmx_problem(), driver(), test_nidaqmx_driver_broken(), test_nidaqmx_driver_not_installed(), test_nothing_missing()

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.13
Nodes (4): core(), Shutter, test_property_widget_refuses_a_missing_property(), Turret

### Community 59 - "test_mydaq_di.py"
Cohesion: 0.18
Nodes (7): InputRig, _lines_where(), test_all_inputs_high(), test_all_inputs_low(), test_inputs_toggle(), test_threshold_falling(), test_threshold_rising()

### Community 60 - "Known problems"
Cohesion: 0.17
Nodes (11): SerialPort, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, Known problems (+3 more)

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "plot_beam_path"
Cohesion: 0.29
Nodes (4): plot_beam_path(), Ideal y = x Reference Line, _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels)

### Community 64 - "make_application"
Cohesion: 0.19
Nodes (6): make_application(), tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_write_panels_disabled_while_disconnected()

### Community 65 - "MicroscopeTab"
Cohesion: 0.17
Nodes (3): MicroscopeTab, test_jog_is_relative(), test_startup_needs_the_hub()

### Community 67 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 68 - "time"
Cohesion: 0.21
Nodes (4): _check_ao(), _check_waveform(), main(), main()

### Community 71 - "tab.py"
Cohesion: 0.12
Nodes (8): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), Ui_DeviceWidgetsPanel, Ui_MicroscopeTab

### Community 75 - "loopback_panel.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 76 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 83 - ".__init__"
Cohesion: 0.07
Nodes (5): DeviceCheck, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 88 - "Robustness"
Cohesion: 0.29
Nodes (5): 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 7. A lost Time Tagger still shows as connected, 8. Most of the program logs nothing, Robustness

### Community 89 - "TE2000Hub"
Cohesion: 0.29
Nodes (5): TE2000Hub, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

### Community 92 - "Fix first"
Cohesion: 0.40
Nodes (5): 1. The microscope's configuration file is missing, 2. Focus has no limit set in the app, 3. Pull requests into `master` merge themselves, 4. Running the workflow by hand merges and deletes the branch, Fix first

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 637 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **45 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `get_scan`, `test_app.py`, `qtbase.py`, `PlotWidget`, `tab.py`, `test_signal_tab.py`, `ConnectPanel`, `ConnectPanel`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_timetagger_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0611764705882353 - nodes in this community are weakly interconnected._
- **Why does `DevicePropertyTable` connect `DevicePropertyTable` to `PropertyWidget`, `test_mm_widgets.py`, `properties_panel.py`, `property_widget.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Should `FocusPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.13538461538461538 - nodes in this community are weakly interconnected._
- **Why does `ShuttersWidget` connect `ShuttersWidget` to `test_mm_widgets.py`, `property_widget.py`, `tab.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07632850241545894 - nodes in this community are weakly interconnected._