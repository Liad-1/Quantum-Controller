# Graph Report - Quantum-Controller  (2026-12-23)

## Corpus Check
- 129 files · ~55,306 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 33 file(s) not represented in the graph (top: .ui 19, .pyi 4, (none) 3)

## Summary
- 1769 nodes · 3451 edges · 101 communities (59 shown, 42 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 217 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `1b7e2423`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_waveform_generator_page.py
- DcPanel
- FocusPanel
- ChannelPanel
- digital/conftest.py
- property_widget.py
- compare.py
- LoopbackPanel
- test_imaging.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- pytest
- tests
- DevicePropertyTable
- loopback.py
- .read_ai
- Instrument
- test_theme_switch.py
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- instruments.py
- test_inputs.py
- MyDaq
- _check_waveform
- mydaq.py
- PlotWidget
- test_app.py
- ZStage
- ConnectPanel
- Microscope
- settings.py
- TimeTaggerDevice
- ShuttersWidget
- README.md
- ScopePanel
- _Aligner
- signal_tab.py
- test_requirements.py
- PropertyWidget
- DevicePanel
- imaging/page.py
- time
- .__init__
- PropertiesPanel
- tests/conftest.py
- QWidget
- test_mm_widgets.py
- WaveformGeneratorPage
- UniblitzShutter
- make_application
- steps
- updates
- qtbase.py
- test_timetagger_page.py
- SettingsPanel
- Relay
- load_config
- numpy
- test_scan_axes.py
- _check_ao
- app.py
- tab.py
- _Aligner
- property_widget.py
- pull_request_template.md
- .__init__
- BoolCheckBox
- ChoiceComboBox
- make_application
- CountsPanel
- create_inner_property_widget
- Outputs
- timetagger.py
- SimulatedTagger
- PlotCanvas
- tab.py
- gui/conftest.py
- find_devices
- ReadOnlyLabel
- time
- live_counts.py
- daq
- StringLineEdit
- ThemeSwitch
- Ui_DevicePanel
- test_main.py

## God Nodes (most connected - your core abstractions)
1. `MyDaq` - 32 edges
2. `set_status()` - 31 edges
3. `make_application()` - 27 edges
4. `ScopeSession` - 26 edges
5. `PropertyWidget` - 25 edges
6. `DevicePropertyTable` - 24 edges
7. `show_error()` - 24 edges
8. `SimulatedDaq` - 23 edges
9. `LoopbackPanel` - 21 edges
10. `VCMD1` - 21 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `9. Much of the core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (101 total, 42 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.14
Nodes (3): DeviceSession, open_device(), 7. A lost Time Tagger still shows as connected

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (17): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "ChannelPanel"
Cohesion: 0.07
Nodes (13): ChannelPanel, SignalTab, Ui_ChannelPanel, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window() (+5 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 8 - "compare.py"
Cohesion: 0.05
Nodes (23): plot_beam_path(), channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short() (+15 more)

### Community 10 - "test_imaging.py"
Cohesion: 0.14
Nodes (19): connect_simulated(), long_signal(), page(), small_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused() (+11 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.14
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "pytest"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "loopback.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 21 - "Instrument"
Cohesion: 0.14
Nodes (3): Instrument, Lamp, PerfectFocus

### Community 22 - "test_theme_switch.py"
Cohesion: 0.20
Nodes (6): plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (8): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 25 - "set_status"
Cohesion: 0.17
Nodes (5): range_text(), set_choices(), LampPanel, set_status(), Ui_LampPanel

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 29 - "microscope.py"
Cohesion: 0.11
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "instruments.py"
Cohesion: 0.15
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 31 - "test_inputs.py"
Cohesion: 0.16
Nodes (7): ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 32 - "MyDaq"
Cohesion: 0.16
Nodes (3): MyDaq, _short(), Loopback

### Community 34 - "mydaq.py"
Cohesion: 0.11
Nodes (10): show_error(), wiring(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers, main() (+2 more)

### Community 35 - "PlotWidget"
Cohesion: 0.16
Nodes (4): PlotWidget, TimeTaggerPage, Ui_TimeTaggerPage, plot()

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (18): App, parse_args(), _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down() (+10 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+17 more)

### Community 45 - "ScopePanel"
Cohesion: 0.12
Nodes (4): ScopePanel, ShutterPanel, Ui_DeviceWidgetsPanel, Ui_ShutterPanel

### Community 46 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 47 - "signal_tab.py"
Cohesion: 0.16
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 48 - "test_requirements.py"
Cohesion: 0.18
Nodes (6): missing_requirements(), _nidaqmx_problem(), driver(), test_nidaqmx_driver_broken(), test_nidaqmx_driver_not_installed(), test_nothing_missing()

### Community 52 - "time"
Cohesion: 0.24
Nodes (3): main(), main(), main()

### Community 54 - "PropertiesPanel"
Cohesion: 0.19
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 55 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 56 - "QWidget"
Cohesion: 0.12
Nodes (4): _block_wheel(), FloatSpinBox, IntSpinBox, _WheelBlocker

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.12
Nodes (5): core(), Shutter, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), Turret

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "make_application"
Cohesion: 0.23
Nodes (4): WaveformGeneratorPage, debug_page(), page(), real_page()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "qtbase.py"
Cohesion: 0.10
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.15
Nodes (12): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts() (+4 more)

### Community 67 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 68 - "numpy"
Cohesion: 0.11
Nodes (14): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform() (+6 more)

### Community 69 - "test_scan_axes.py"
Cohesion: 0.14
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "_check_ao"
Cohesion: 0.22
Nodes (3): _check_ao(), DeviceLost, test_zero()

### Community 74 - "app.py"
Cohesion: 0.12
Nodes (9): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+1 more)

### Community 75 - "tab.py"
Cohesion: 0.24
Nodes (4): DeviceWidgetsPanel, _property_widget(), factory(), turrets_panel()

### Community 76 - "_Aligner"
Cohesion: 0.10
Nodes (20): SerialPort, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, 1. The microscope's configuration file is missing (+12 more)

### Community 79 - ".__init__"
Cohesion: 0.07
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 82 - "make_application"
Cohesion: 0.07
Nodes (8): make_application(), ScopeSession, failed(), show_error(), Worker, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 86 - "timetagger.py"
Cohesion: 0.20
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 87 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 88 - "PlotCanvas"
Cohesion: 0.17
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 89 - "tab.py"
Cohesion: 0.07
Nodes (12): MicroscopeTab, Ui_MicroscopeTab, TE2000Hub, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture, tab() (+4 more)

### Community 91 - "find_devices"
Cohesion: 0.33
Nodes (3): device_kind(), find_devices(), list_devices()

### Community 93 - "time"
Cohesion: 0.23
Nodes (10): demo_aux(), demo_exposures(), demo_gate(), demo_open_close(), demo_open_reset(), demo_pulse_train(), demo_trigger(), demo_trigger_reset() (+2 more)

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 716 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `mydaq.py`, `test_app.py`, `pyside6_qtwidgets`, `ChannelPanel`, `ConnectPanel`, `app.py`, `tab.py`, `ScopePanel`, `.__init__`, `DevicePanel`, `imaging/page.py`, `Outputs`, `ConnectPanel`, `qtbase.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `MyDaq` (e.g. with `16. The app and the hardware tests can still disturb each other` and `Loopback`) actually correct?**
  _`MyDaq` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `MyDaq` connect `MyDaq` to `test_imaging.py`, `_check_waveform`, `mydaq.py`, `_check_ao`, `_Aligner`, `.read_ai`, `analog/conftest.py`, `test_stop.py`, `daq`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `ChannelPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.06568832983927324 - nodes in this community are weakly interconnected._
- **Why does `make_application()` connect `make_application` to `test_timetagger_page.py`, `test_waveform_generator_page.py`, `mydaq.py`, `test_app.py`, `ChannelPanel`, `app.py`, `test_imaging.py`, `tab.py`, `make_application`, `test_mm_widgets.py`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._