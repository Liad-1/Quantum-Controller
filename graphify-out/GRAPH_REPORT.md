# Graph Report - Quantum-Controller  (2026-12-29)

## Corpus Check
- 170 files · ~81,179 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .ui 25, (none) 4, .pyi 4)

## Summary
- 2530 nodes · 5055 edges · 142 communities (79 shown, 63 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 287 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `f2b5bb50`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .read_ai
- test_waveform_generator_page.py
- DcPanel
- ports.py
- test_signals.py
- .__init__
- digital/conftest.py
- test_mm_widgets.py
- test_imaging.py
- LoopbackPanel
- test_signal_tab.py
- mydaq.py
- Word Doc Generator
- Graphify Usage Rules
- Ui_DevicePanel
- tests
- DevicePropertyTable
- PropertyWidget
- .__init__
- Instrument
- config.py
- ConnectPanel
- analog/conftest.py
- numpy
- TaggerSession
- build
- env
- .open
- App
- SettingsPanel
- settings.py
- _check_waveform
- load_config
- .__init__
- test_app.py
- DeviceSession
- ConnectPanel
- Instrument
- test_settings.py
- PE4000
- ShuttersWidget
- FakeCore
- TangoStage
- test_style.py
- coolled.py
- microscope.py
- Instrument
- DevicePanel
- show_error
- test_driver_problem.py
- ScopePanel
- test_inputs.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- DeviceWidgetsPanel
- UniblitzShutter
- test_microscope_tab.py
- steps
- updates
- ._try_update_from_core
- _sweep
- TitlePage
- Relay
- ConnectPanel
- test_scan_axes.py
- FakeCore
- SimulatedSerial
- config.py
- .__init__
- ScanPanel
- MMPort
- pull_request_template.md
- d_a_sync.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- make_application
- .auto_connect
- check_settings
- GUI
- make_application
- PlotWidget
- FocusPanel
- TimeTaggerPage
- .__init__
- ReadOnlyLabel
- time
- PPropValueWidget
- mydaq.py
- test_auto_loader.py
- Installing the lab PC runner hook
- test_main.py
- MyDaq
- test_stop.py
- coolled/page.py
- ._back_to_dc
- Microscope
- Ui_LampPanel
- reviews
- Worker
- AutoLoader
- GridPosition
- 2. Software workflow
- LabeledSlider
- Ui_DcPanel
- Channel
- PropertiesPanel
- test_timetagger_page.py
- LoadingScreen
- create_inner_property_widget
- .write
- DevicesTab
- DeviceCheck
- small_signal
- microscope/base.py
- 2. Module dependencies
- ThemeSwitch
- test_style.py
- Known problems
- test_startup_check_reports_every_device
- Robustness
- tests/conftest.py
- coolled/session.py
- find_devices
- device_property_table.py
- test_stop.py
- StringLineEdit
- ImagingPage

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 39 edges
2. `make_application()` - 38 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `TangoStage` - 27 edges
6. `Worker` - 26 edges
7. `ScopeSession` - 26 edges
8. `show_error()` - 26 edges
9. `get_scan()` - 26 edges
10. `PropertyWidget` - 24 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2. Module dependencies` --references--> `TE2000Hub`  [INFERRED]
  docs/architecture.md → app/hardware/microscope.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/mydaq.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (142 total, 63 thin omitted)

### Community 0 - ".read_ai"
Cohesion: 0.25
Nodes (4): slow(), _analyze_sine(), test_noise(), test_sine_waveform()

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.13
Nodes (20): connect(), enabled_kinds(), finish(), ni_device(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused() (+12 more)

### Community 3 - "ports.py"
Cohesion: 0.09
Nodes (14): identify(), Supported, _description(), _device_ids(), list_ports(), Port, _PropertyKey, _reported_name() (+6 more)

### Community 4 - "test_signals.py"
Cohesion: 0.06
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "test_mm_widgets.py"
Cohesion: 0.11
Nodes (4): core(), Shutter, test_property_widget_refuses_a_missing_property(), Turret

### Community 8 - "test_imaging.py"
Cohesion: 0.18
Nodes (17): connect_simulated(), long_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+9 more)

### Community 10 - "test_signal_tab.py"
Cohesion: 0.09
Nodes (13): SignalTab, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_empty_time_window_shows_the_whole_signal() (+5 more)

### Community 11 - "mydaq.py"
Cohesion: 0.14
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.05
Nodes (37): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+29 more)

### Community 19 - "PropertyWidget"
Cohesion: 0.11
Nodes (3): _property_widget(), turrets_panel(), PropertyWidget

### Community 20 - ".__init__"
Cohesion: 0.19
Nodes (3): SelectorTab, Ui_MainWindow, Ui_SelectorTab

### Community 22 - "config.py"
Cohesion: 0.12
Nodes (18): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, config(), lines(), scan_config(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check() (+10 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "numpy"
Cohesion: 0.19
Nodes (14): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+6 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 29 - ".open"
Cohesion: 0.14
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 30 - "App"
Cohesion: 0.11
Nodes (3): App, job(), Worker

### Community 32 - "settings.py"
Cohesion: 0.18
Nodes (8): apply_saved_scan(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (17): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+9 more)

### Community 36 - "test_app.py"
Cohesion: 0.09
Nodes (13): parse_args(), _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_only_the_generator_kind_connected_is_available() (+5 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 40 - "test_settings.py"
Cohesion: 0.06
Nodes (27): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_pressing_x_ends_the_program(), pixels(), start() (+19 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 44 - "FakeCore"
Cohesion: 0.20
Nodes (8): Lamp, FakeCore, test_everything_at_once(), test_nothing_to_change_sends_nothing(), test_on_must_be_true_or_false(), test_one_wrong_value_sends_nothing(), test_voltages_beyond_the_limits_are_refused(), test_voltages_up_to_the_limits_are_sent()

### Community 45 - "TangoStage"
Cohesion: 0.09
Nodes (4): FakeTango, main(), TangoError, TangoStage

### Community 46 - "test_style.py"
Cohesion: 0.21
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 47 - "coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 48 - "microscope.py"
Cohesion: 0.11
Nodes (11): _serial_core(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm(), unload_all(), main() (+3 more)

### Community 49 - "Instrument"
Cohesion: 0.15
Nodes (7): connect(), FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 52 - "test_driver_problem.py"
Cohesion: 0.19
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 54 - "test_inputs.py"
Cohesion: 0.13
Nodes (9): run_loopback(), ai_channels(), test_configured_scan_loopback(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting() (+1 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.25
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_alignment.py"
Cohesion: 0.15
Nodes (15): _Aligner, _find_start(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate(), test_constant_signal_uses_the_measured_time() (+7 more)

### Community 58 - "DeviceWidgetsPanel"
Cohesion: 0.23
Nodes (3): DeviceWidgetsPanel, factory(), Ui_DeviceWidgetsPanel

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "test_microscope_tab.py"
Cohesion: 0.14
Nodes (6): tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 67 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 72 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "config.py"
Cohesion: 0.08
Nodes (13): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+5 more)

### Community 79 - "d_a_sync.py"
Cohesion: 0.09
Nodes (16): _valid_correlation(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_zero(), main() (+8 more)

### Community 82 - "ScopeSession"
Cohesion: 0.09
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 83 - "make_application"
Cohesion: 0.15
Nodes (7): make_application(), page(), debug_page(), page(), real_page(), test_the_page_does_not_wait_for_the_driver(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 85 - "check_settings"
Cohesion: 0.22
Nodes (7): check_settings(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_new_scan_is_used_everywhere_and_saved(), test_scan_shows_the_ports_of_the_generator(), test_scan_that_cannot_be_saved_is_still_used(), test_unusable_scan_is_refused(), type_scan()

### Community 87 - "make_application"
Cohesion: 0.17
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

### Community 88 - "PlotWidget"
Cohesion: 0.11
Nodes (5): follow_theme(), PlotCanvas, print_colors(), show_error(), swap_colors()

### Community 91 - ".__init__"
Cohesion: 0.13
Nodes (4): ShutterPanel, MicroscopeTab, Ui_MicroscopeTab, Ui_ShutterPanel

### Community 93 - "time"
Cohesion: 0.06
Nodes (27): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+19 more)

### Community 95 - "mydaq.py"
Cohesion: 0.09
Nodes (5): DaqError, open_device(), Stopped, wiring(), Micro-Manager drivers

### Community 96 - "test_auto_loader.py"
Cohesion: 0.19
Nodes (11): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+3 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "test_main.py"
Cohesion: 0.09
Nodes (13): Application, _end_process(), leave(), 2.1 Whole run, main(), FakeApp, FakeLoader, test_a_stuck_driver_does_not_keep_the_program_running() (+5 more)

### Community 102 - "coolled/page.py"
Cohesion: 0.06
Nodes (13): AllPanel, LightPanel, set_quietly(), ChannelPanel, _note(), OutputsPanel, CoolLEDPage, UnitPanel (+5 more)

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 111 - "GridPosition"
Cohesion: 0.05
Nodes (23): channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+15 more)

### Community 112 - "2. Software workflow"
Cohesion: 0.25
Nodes (5): 2.2 Start-up port scan, 2.3 General loop, 2.5 Exit, 2.6 Threads over time, 2. Software workflow

### Community 116 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 117 - "PropertiesPanel"
Cohesion: 0.16
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.05
Nodes (26): _bins(), _check_trigger(), _library(), list_taggers(), open_tagger(), SimulatedTagger, TimeTaggerDevice, choose_second() (+18 more)

### Community 121 - ".write"
Cohesion: 0.29
Nodes (4): _describe(), job(), failed(), show_error()

### Community 127 - "small_signal"
Cohesion: 0.33
Nodes (4): page(), small_signal(), test_without_driver_debug_mode_can_still_connect_the_simulated_device(), test_without_driver_the_panels_are_greyed_out_and_it_says_why()

### Community 128 - "microscope/base.py"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 129 - "2. Module dependencies"
Cohesion: 0.20
Nodes (8): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, Quantum Controller — architecture, 1. Build, test and release, Quantum Controller — workflows

### Community 131 - "test_style.py"
Cohesion: 0.11
Nodes (9): PlotWidget, plot_ao_outputs(), plot_beam_path(), load_choice(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots() (+1 more)

### Community 132 - "Known problems"
Cohesion: 0.17
Nodes (12): 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 16. The app and the hardware tests can still disturb each other, 2. Focus has no limit set in the app, Fix first, Known problems (+4 more)

### Community 134 - "Robustness"
Cohesion: 0.33
Nodes (5): start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 8. Most of the program logs nothing, Robustness

### Community 135 - "tests/conftest.py"
Cohesion: 0.23
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 138 - "find_devices"
Cohesion: 0.29
Nodes (4): device_kind(), find_devices(), list_devices(), test_package_missing()

### Community 139 - "device_property_table.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 140 - "test_stop.py"
Cohesion: 0.18
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

## Knowledge Gaps
- **4 isolated node(s):** `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 997 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **63 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Worker` connect `Worker` to `test_main.py`, `ports.py`, `pyside6_qtwidgets`, `coolled/session.py`, `LoopbackPanel`, `microscope.py`, `ScopeSession`, `DevicePanel`, `config.py`, `test_timetagger_page.py`, `PlotWidget`, `TaggerSession`, `.open`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **What connects `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12962962962962962 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `microscope/base.py` to `test_style.py`, `test_signals.py`, `test_signal_tab.py`, `ImagingPage`, `PropertyWidget`, `config.py`, `ConnectPanel`, `ConnectPanel`, `DevicePanel`, `DeviceWidgetsPanel`, `ConnectPanel`, `pyside6_qtwidgets`, `.__init__`, `ScanPanel`, `make_application`, `PlotWidget`, `.__init__`, `mydaq.py`, `DevicesTab`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `ports.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08888888888888889 - nodes in this community are weakly interconnected._
- **Why does `App` connect `App` to `coolled.py`, `TangoStage`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05706760316066725 - nodes in this community are weakly interconnected._