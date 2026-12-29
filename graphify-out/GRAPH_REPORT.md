# Graph Report - Quantum-Controller  (2026-12-29)

## Corpus Check
- 166 files · ~79,516 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .ui 25, (none) 4, .pyi 4)

## Summary
- 2492 nodes · 5016 edges · 143 communities (79 shown, 64 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 282 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `26ea0292`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- gui/app.py
- test_waveform_generator_page.py
- DcPanel
- ports.py
- test_signals.py
- app/app.py
- test_first_window.py
- test_mm_widgets.py
- test_imaging.py
- LoopbackPanel
- test_signal_tab.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- compare.py
- tests
- DevicePropertyTable
- PropertyWidget
- SignalTab
- ConnectPanel
- config.py
- ConnectPanel
- analog/conftest.py
- numpy
- TaggerSession
- build
- env
- .open
- App
- ConnectPanel
- ScanPanel
- config.py
- load_config
- .__init__
- test_app.py
- set_status
- DevicePanel
- Instrument
- test_settings.py
- PE4000
- test_stop.py
- FakeCore
- TangoStage
- test_style.py
- coolled.py
- Microscope
- ImagingPage
- ZStage
- show_error
- test_driver_problem.py
- Any
- test_miodaq_analog.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- DeviceWidgetsPanel
- UniblitzShutter
- test_microscope_tab.py
- steps
- updates
- MioDaq
- TitlePage
- Relay
- settings.py
- test_scan_axes.py
- FakeCore
- SimulatedSerial
- theme.py
- instruments.py
- tests/conftest.py
- make_application
- pull_request_template.md
- find_devices
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- WaveformGeneratorPage
- Channel
- FloatSpinBox
- GUI
- Marzhauser/test.py
- PlotWidget
- FocusPanel
- timetagger/page.py
- .__init__
- ReadOnlyLabel
- time
- property_widget.py
- gui/app.py
- test_auto_loader.py
- Installing the lab PC runner hook
- test_main.py
- LoadingScreen
- ScopePanel
- test_stop.py
- coolled/page.py
- .write
- shutter_panel.py
- Ui_DevicePanel
- reviews
- Worker
- LampPanel
- AutoLoader
- config
- 2. Software workflow
- LabeledSlider
- Ui_DcPanel
- FakeTask
- PropertiesPanel
- test_timetagger_page.py
- MMPort
- FakeTango
- leave
- debug_page
- microscope.py
- DeviceCheck
- DeviceSession
- microscope/base.py
- 2. Module dependencies
- finish
- test_theme_switch.py
- Known problems
- .__init__
- Robustness
- coolled/session.py
- miodaq.py
- StringLineEdit
- Ui_SignalTab
- test_the_page_does_not_wait_for_the_driver

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 39 edges
2. `make_application()` - 38 edges
3. `MioDaq` - 34 edges
4. `PE4000` - 29 edges
5. `get_scan()` - 28 edges
6. `TangoStage` - 27 edges
7. `ScopeSession` - 26 edges
8. `show_error()` - 26 edges
9. `SimulatedDaq` - 25 edges
10. `Worker` - 25 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `2.1 Whole run` --references--> `Application`  [INFERRED]
  docs/workflows.md → app/app.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/miodaq.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (143 total, 64 thin omitted)

### Community 0 - "gui/app.py"
Cohesion: 0.09
Nodes (4): _role_names(), CoolLEDPage, DevicesTab, ThemeSwitch

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (14): connect(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine(), test_debug_mode_plays_the_configured_signal(), test_digital_line_is_set_at_once() (+6 more)

### Community 3 - "ports.py"
Cohesion: 0.09
Nodes (14): identify(), Supported, _description(), _device_ids(), list_ports(), Port, _PropertyKey, _reported_name() (+6 more)

### Community 4 - "test_signals.py"
Cohesion: 0.08
Nodes (18): ChannelPanel, Ui_ChannelPanel, loop_samples(), make_signal(), make_wave(), signal_options(), test_changing_a_scan_signal_leaves_the_scan_alone(), test_closest_option_stays_on_the_same_axis() (+10 more)

### Community 5 - "app/app.py"
Cohesion: 0.12
Nodes (6): Application, MainWindow, check_settings(), parse_args(), set_class_icon(), main()

### Community 6 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 7 - "test_mm_widgets.py"
Cohesion: 0.06
Nodes (8): device_icon(), icon(), ShuttersWidget, core(), Shutter, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), Turret

### Community 8 - "test_imaging.py"
Cohesion: 0.14
Nodes (24): connect_simulated(), long_signal(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero() (+16 more)

### Community 10 - "test_signal_tab.py"
Cohesion: 0.14
Nodes (12): scan_rate(), _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_empty_time_window_shows_the_whole_signal(), test_invalid_number_shows_error_on_enter() (+4 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.14
Nodes (5): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed(), test_a_line_the_device_lacks_is_refused_before_anything_is_sent()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "compare.py"
Cohesion: 0.06
Nodes (22): channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+14 more)

### Community 15 - "tests"
Cohesion: 0.05
Nodes (37): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+29 more)

### Community 21 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 22 - "config.py"
Cohesion: 0.11
Nodes (16): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, lines(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check(), test_both_axes_beyond_the_limit_are_reported(), test_coordinates_are_the_pixels_in_um() (+8 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.11
Nodes (8): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), main()

### Community 25 - "numpy"
Cohesion: 0.21
Nodes (14): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+6 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 29 - ".open"
Cohesion: 0.13
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 31 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 33 - "config.py"
Cohesion: 0.12
Nodes (5): driver_problem(), errors(), scan_file(), theme_file(), test_pressing_x_ends_the_program()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (17): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+9 more)

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (14): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+6 more)

### Community 37 - "set_status"
Cohesion: 0.14
Nodes (3): set_status(), plot_beam_path(), closest_option()

### Community 39 - "Instrument"
Cohesion: 0.12
Nodes (3): Instrument, PerfectFocus, TE2000Hub

### Community 40 - "test_settings.py"
Cohesion: 0.13
Nodes (15): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_bad_settings_are_reported_and_not_used(), test_first_start_writes_a_file_that_changes_nothing(), test_from_source_only_the_saved_scan_is_used() (+7 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 42 - "test_stop.py"
Cohesion: 0.18
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 44 - "FakeCore"
Cohesion: 0.20
Nodes (8): Lamp, FakeCore, test_everything_at_once(), test_nothing_to_change_sends_nothing(), test_on_must_be_true_or_false(), test_one_wrong_value_sends_nothing(), test_voltages_beyond_the_limits_are_refused(), test_voltages_up_to_the_limits_are_sent()

### Community 45 - "TangoStage"
Cohesion: 0.12
Nodes (3): main(), TangoError, TangoStage

### Community 46 - "test_style.py"
Cohesion: 0.15
Nodes (5): PlotWidget, plot(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 47 - "coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 48 - "Microscope"
Cohesion: 0.15
Nodes (4): Microscope, test_the_two_cores_take_turns(), light(), scope()

### Community 51 - "show_error"
Cohesion: 0.07
Nodes (6): Outputs, show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel

### Community 52 - "test_driver_problem.py"
Cohesion: 0.19
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 54 - "test_miodaq_analog.py"
Cohesion: 0.08
Nodes (18): run_loopback(), ai_channels(), slow(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy() (+10 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.25
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

### Community 58 - "DeviceWidgetsPanel"
Cohesion: 0.20
Nodes (5): DeviceWidgetsPanel, _property_widget(), factory(), turrets_panel(), Ui_DeviceWidgetsPanel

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

### Community 64 - "MioDaq"
Cohesion: 0.07
Nodes (10): _check_ao(), _check_line(), _check_waveform(), DeviceLost, MioDaq, _short(), 2.4 Measurement branches, daq() (+2 more)

### Community 67 - "settings.py"
Cohesion: 0.17
Nodes (8): apply_saved_scan(), _exposure(), _input_pair(), _not_negative(), _number(), _pair(), _positive_pair(), _range()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 72 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "theme.py"
Cohesion: 0.11
Nodes (9): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+1 more)

### Community 75 - "instruments.py"
Cohesion: 0.18
Nodes (5): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice

### Community 76 - "tests/conftest.py"
Cohesion: 0.22
Nodes (5): _hardware_folder(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 77 - "make_application"
Cohesion: 0.15
Nodes (11): App, make_application(), make_window(), make(), page(), page(), small_signal(), test_new_scan_is_used_everywhere_and_saved() (+3 more)

### Community 79 - "find_devices"
Cohesion: 0.50
Nodes (3): find_devices(), _is_miodaq(), test_package_missing()

### Community 82 - "ScopeSession"
Cohesion: 0.11
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 84 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 88 - "PlotWidget"
Cohesion: 0.12
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 93 - "time"
Cohesion: 0.05
Nodes (33): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+25 more)

### Community 94 - "property_widget.py"
Cohesion: 0.19
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 95 - "gui/app.py"
Cohesion: 0.19
Nodes (3): SelectorTab, Ui_MainWindow, Ui_SelectorTab

### Community 96 - "test_auto_loader.py"
Cohesion: 0.19
Nodes (11): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+3 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "test_main.py"
Cohesion: 0.15
Nodes (7): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel(), window()

### Community 102 - "coolled/page.py"
Cohesion: 0.06
Nodes (12): AllPanel, LightPanel, set_quietly(), ChannelPanel, _note(), OutputsPanel, UnitPanel, Ui_CoolLEDAllPanel (+4 more)

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 111 - "config"
Cohesion: 0.29
Nodes (3): defaults(), config(), scan_config()

### Community 112 - "2. Software workflow"
Cohesion: 0.22
Nodes (6): 2.1 Whole run, 2.2 Start-up port scan, 2.3 General loop, 2.5 Exit, 2.6 Threads over time, 2. Software workflow

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (25): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, choose_second(), connect() (+17 more)

### Community 121 - "leave"
Cohesion: 0.33
Nodes (3): _end_process(), leave(), test_a_stuck_driver_does_not_keep_the_program_running()

### Community 122 - "debug_page"
Cohesion: 0.29
Nodes (3): debug_page(), page(), real_page()

### Community 123 - "microscope.py"
Cohesion: 0.10
Nodes (11): _describe(), job(), _serial_core(), _check_config(), connect(), find_mm(), new_core(), open_microscope() (+3 more)

### Community 129 - "2. Module dependencies"
Cohesion: 0.20
Nodes (8): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, Quantum Controller — architecture, 1. Build, test and release, Quantum Controller — workflows

### Community 130 - "finish"
Cohesion: 0.38
Nodes (5): finish(), ni_device(), test_failed_device_does_not_fall_back_in_normal_mode(), test_no_simulated_device_in_normal_mode(), test_only_miodaqs_are_listed()

### Community 131 - "test_theme_switch.py"
Cohesion: 0.22
Nodes (7): plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 132 - "Known problems"
Cohesion: 0.17
Nodes (12): 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 16. The app and the hardware tests can still disturb each other, 2. Focus has no limit set in the app, Fix first, Known problems (+4 more)

### Community 134 - "Robustness"
Cohesion: 0.22
Nodes (6): start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 7. A lost Time Tagger still shows as connected, 8. Most of the program logs nothing, Robustness

### Community 140 - "miodaq.py"
Cohesion: 0.10
Nodes (15): DaqError, open_device(), pulse_ticks(), step_pulses(), Stopped, wiring(), Micro-Manager drivers, names() (+7 more)

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 981 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **64 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `gui/app.py`, `microscope/base.py`, `device_property_table.py`, `SignalTab`, `ConnectPanel`, `config.py`, `ConnectPanel`, `ConnectPanel`, `ScanPanel`, `DevicePanel`, `ImagingPage`, `show_error`, `DeviceWidgetsPanel`, `pyside6_qtwidgets`, `WaveformGeneratorPage`, `PlotWidget`, `timetagger/page.py`, `shutter_panel.py`, `LampPanel`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `gui/app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08831908831908832 - nodes in this community are weakly interconnected._
- **Why does `ChannelPanel` connect `test_signals.py` to `show_error`, `SignalTab`, `set_status`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `ports.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08708708708708708 - nodes in this community are weakly interconnected._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0782608695652174 - nodes in this community are weakly interconnected._
- **Should `app/app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._