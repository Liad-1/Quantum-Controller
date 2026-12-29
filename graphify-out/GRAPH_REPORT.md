# Graph Report - Quantum-Controller  (2026-12-29)

## Corpus Check
- 170 files · ~84,593 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 41 file(s) not represented in the graph (top: .ui 26, (none) 4, .pyi 4)

## Summary
- 2618 nodes · 5304 edges · 148 communities (91 shown, 57 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 305 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `aabc6b2a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_mm_widgets.py
- test_waveform_generator_page.py
- DcPanel
- test_ports.py
- test_signals.py
- MainWindow
- ShuttersWidget
- PhotonPanel
- test_imaging.py
- LoopbackPanel
- SignalTab
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- TRANSFER view ("Sent vs received")
- tests
- DevicePropertyTable
- device_property_table.py
- TimeTaggerDevice
- ConnectPanel
- get_scan
- ConnectPanel
- analog/conftest.py
- numpy
- TaggerSession
- build
- env
- LightSession
- App
- ConnectPanel
- Ui_DeviceWidgetsPanel
- SimulatedTagger
- load_config
- .__init__
- test_app.py
- miodaq.py
- DevicePanel
- Instrument
- test_settings.py
- PE4000
- test_stop.py
- FakeCore
- TangoStage
- test_theme_switch.py
- coolled.py
- Microscope
- ImagingPage
- ZStage
- CountsPanel
- DeviceSession
- PropertyWidget
- test_inputs.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- DeviceWidgetsPanel
- UniblitzShutter
- test_miodaq_analog.py
- steps
- updates
- LiveComparison
- MioDaq
- .__init__
- .start
- settings.py
- test_scan_axes.py
- FakeCore
- SimulatedSerial
- startup.py
- instruments.py
- ports.py
- App
- pull_request_template.md
- gui/app.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- WaveformGeneratorPage
- test_signal_tab.py
- Outputs
- GUI
- compare.py
- PlotWidget
- tests/conftest.py
- ScopePanel
- lab
- ReadOnlyLabel
- time
- create_inner_property_widget
- GridPosition
- test_auto_loader.py
- Installing the lab PC runner hook
- test_main.py
- timetagger.py
- .__init__
- test_stop.py
- coolled.py
- test_first_window.py
- FocusPanel
- Ui_DevicePanel
- reviews
- Worker
- test_driver_problem.py
- AutoLoader
- MMPort
- LabeledSlider
- Any
- ChannelPanel
- debug_page
- PropertiesPanel
- test_timetagger_page.py
- finish
- scan_rate
- live_counts.py
- find_ports
- microscope.py
- DeviceCheck
- .__init__
- set_status
- 2. Software workflow
- Ui_SignalTab
- test_the_page_does_not_wait_for_the_driver
- Known problems
- LoadingScreen
- make_application
- Channel
- config
- LampPanel
- FloatSpinBox
- test_step_pulses.py
- 2. Module dependencies
- StringLineEdit
- Robustness
- find_devices
- .__init__
- .__init__

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 45 edges
2. `make_application()` - 38 edges
3. `MioDaq` - 34 edges
4. `get_scan()` - 31 edges
5. `PE4000` - 29 edges
6. `show_error()` - 29 edges
7. `TangoStage` - 27 edges
8. `AutoLoader` - 26 edges
9. `SimulatedDaq` - 25 edges
10. `ScopeSession` - 25 edges

## Surprising Connections (you probably didn't know these)
- `2.1 Whole run` --references--> `Application`  [INFERRED]
  docs/workflows.md → app/app.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2. Module dependencies` --references--> `TE2000Hub`  [INFERRED]
  docs/architecture.md → app/hardware/microscope.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/miodaq.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (148 total, 57 thin omitted)

### Community 0 - "test_mm_widgets.py"
Cohesion: 0.11
Nodes (4): core(), Shutter, test_property_widget_refuses_a_missing_property(), Turret

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.18
Nodes (13): connect(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine(), test_debug_mode_plays_the_configured_signal(), test_digital_line_is_set_at_once() (+5 more)

### Community 2 - "DcPanel"
Cohesion: 0.15
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "test_ports.py"
Cohesion: 0.14
Nodes (8): identify(), can_ask(), Port, 2.2 Start-up port scan, test_identify(), test_list_leaves_out_hubs_parts_and_the_usb_side_of_com_ports(), test_only_rs232_ports_are_asked(), test_this_pc_can_be_listed()

### Community 4 - "test_signals.py"
Cohesion: 0.08
Nodes (19): ChannelPanel, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options(), test_changing_a_scan_signal_leaves_the_scan_alone() (+11 more)

### Community 5 - "MainWindow"
Cohesion: 0.17
Nodes (3): Application, MainWindow, main()

### Community 7 - "PhotonPanel"
Cohesion: 0.08
Nodes (9): PhotonPanel, Ui_PhotonPanel, find_steps(), pixel_indices(), test_an_axis_of_one_pixel(), test_every_pixel_of_the_default_scan_once(), test_line_scan_stays_on_one_row(), test_order_of_the_pixels() (+1 more)

### Community 8 - "test_imaging.py"
Cohesion: 0.11
Nodes (25): connect_simulated(), long_signal(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero() (+17 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.15
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 15 - "tests"
Cohesion: 0.05
Nodes (37): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+29 more)

### Community 19 - "device_property_table.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 20 - "TimeTaggerDevice"
Cohesion: 0.18
Nodes (3): TimeTaggerDevice, test_pixels_are_counted_from_each_pulse_on(), test_real_driver_calls()

### Community 21 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 22 - "get_scan"
Cohesion: 0.10
Nodes (18): ScanPanel, Ui_ScanPanel, check_scan_fits(), generate_raster_waveform(), ScanConfigError, lines(), scan_config(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check() (+10 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.11
Nodes (8): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), main()

### Community 25 - "numpy"
Cohesion: 0.20
Nodes (14): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+6 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 29 - "LightSession"
Cohesion: 0.08
Nodes (5): LightSession, failed(), failed(), show_error(), Relay

### Community 30 - "App"
Cohesion: 0.11
Nodes (3): App, job(), Worker

### Community 31 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 33 - "SimulatedTagger"
Cohesion: 0.17
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (19): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+11 more)

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (14): parse_args(), _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title() (+6 more)

### Community 37 - "miodaq.py"
Cohesion: 0.12
Nodes (4): show_error(), wiring(), get_scan(), Micro-Manager drivers

### Community 40 - "test_settings.py"
Cohesion: 0.08
Nodes (24): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_pressing_x_ends_the_program(), test_photon_channels_are_listed_and_saved(), defaults() (+16 more)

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
Cohesion: 0.09
Nodes (4): FakeTango, main(), TangoError, TangoStage

### Community 46 - "test_theme_switch.py"
Cohesion: 0.08
Nodes (12): PlotWidget, plot_ao_outputs(), load_choice(), plot(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors(), test_choice_is_remembered() (+4 more)

### Community 47 - "coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 48 - "Microscope"
Cohesion: 0.13
Nodes (5): _serial_core(), Microscope, test_the_two_cores_take_turns(), light(), scope()

### Community 50 - "ZStage"
Cohesion: 0.12
Nodes (4): _describe(), job(), PFSOffset, ZStage

### Community 51 - "CountsPanel"
Cohesion: 0.07
Nodes (6): CountsPanel, TimeTaggerPage, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 54 - "test_inputs.py"
Cohesion: 0.13
Nodes (9): run_loopback(), ai_channels(), test_channel_counts(), FakeChannels, FakeTask, test_default_inputs(), test_inputs_follow_the_setting(), test_loopback_results_name_the_inputs() (+1 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.21
Nodes (13): connect(), page(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected() (+5 more)

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "test_miodaq_analog.py"
Cohesion: 0.16
Nodes (9): slow(), _analyze_sine(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform() (+1 more)

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "MioDaq"
Cohesion: 0.07
Nodes (10): _check_ao(), _check_line(), _check_waveform(), DeviceLost, MioDaq, _short(), 2.4 Measurement branches, daq() (+2 more)

### Community 65 - ".__init__"
Cohesion: 0.09
Nodes (5): SelectorTab, ThemeSwitch, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 66 - ".start"
Cohesion: 0.16
Nodes (3): Ui_CoolLEDAllPanel, Ui_CoolLEDOutputsPanel, Ui_CoolLEDUnitPanel

### Community 67 - "settings.py"
Cohesion: 0.14
Nodes (8): apply_saved_scan(), _exposure(), _input_pair(), _not_negative(), _number(), _pair(), _positive_pair(), _range()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.14
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.14
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 72 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "startup.py"
Cohesion: 0.07
Nodes (13): check_settings(), set_class_icon(), apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), plot_beam_path() (+5 more)

### Community 75 - "instruments.py"
Cohesion: 0.11
Nodes (7): MicroscopeTab, FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 76 - "ports.py"
Cohesion: 0.18
Nodes (8): _description(), _device_ids(), list_ports(), _PropertyKey, _reported_name(), _serialcomm(), _usb_name(), _value()

### Community 77 - "App"
Cohesion: 0.17
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

### Community 79 - "gui/app.py"
Cohesion: 0.09
Nodes (3): Supported, DevicesTab, open_device()

### Community 82 - "ScopeSession"
Cohesion: 0.05
Nodes (11): ScopeSession, failed(), tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors() (+3 more)

### Community 84 - "test_signal_tab.py"
Cohesion: 0.19
Nodes (9): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), test_signal_parameters_must_be_finite(), test_time_window_must_be_positive() (+1 more)

### Community 87 - "compare.py"
Cohesion: 0.22
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotWidget"
Cohesion: 0.12
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 89 - "tests/conftest.py"
Cohesion: 0.09
Nodes (10): _hardware_folder(), no_real_ports_are_asked(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), driver_problem(), errors() (+2 more)

### Community 91 - "lab"
Cohesion: 0.13
Nodes (5): find_microscope(), lab(), test_no_microscope(), test_the_answer(), test_the_ports_are_asked_until_it_answers()

### Community 93 - "time"
Cohesion: 0.07
Nodes (26): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+18 more)

### Community 94 - "create_inner_property_widget"
Cohesion: 0.19
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 96 - "test_auto_loader.py"
Cohesion: 0.18
Nodes (13): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+5 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "test_main.py"
Cohesion: 0.17
Nodes (6): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel()

### Community 99 - "timetagger.py"
Cohesion: 0.17
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 102 - "coolled.py"
Cohesion: 0.13
Nodes (5): AllPanel, LightPanel, set_quietly(), OutputsPanel, UnitPanel

### Community 103 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 109 - "test_driver_problem.py"
Cohesion: 0.21
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 110 - "AutoLoader"
Cohesion: 0.16
Nodes (4): AutoLoader, done(), failed(), ask()

### Community 115 - "ChannelPanel"
Cohesion: 0.31
Nodes (3): ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 116 - "debug_page"
Cohesion: 0.29
Nodes (3): debug_page(), page(), real_page()

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.14
Nodes (17): choose_second(), connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting() (+9 more)

### Community 119 - "finish"
Cohesion: 0.38
Nodes (5): finish(), ni_device(), test_failed_device_does_not_fall_back_in_normal_mode(), test_no_simulated_device_in_normal_mode(), test_only_miodaqs_are_listed()

### Community 120 - "scan_rate"
Cohesion: 0.40
Nodes (3): scan_rate(), test_build_waveform_shape(), test_empty_time_window_shows_the_whole_signal()

### Community 123 - "microscope.py"
Cohesion: 0.10
Nodes (10): ask_microscope(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), serial_core(), start_mm() (+2 more)

### Community 128 - "set_status"
Cohesion: 0.13
Nodes (6): range_text(), set_choices(), _property_widget(), turrets_panel(), show_error(), set_status()

### Community 129 - "2. Software workflow"
Cohesion: 0.17
Nodes (7): _end_process(), leave(), 2.1 Whole run, 2.3 General loop, 2.5 Exit, 2.6 Threads over time, 2. Software workflow

### Community 132 - "Known problems"
Cohesion: 0.17
Nodes (12): 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 16. The app and the hardware tests can still disturb each other, 2. Focus has no limit set in the app, Fix first, Known problems (+4 more)

### Community 134 - "make_application"
Cohesion: 0.24
Nodes (7): make_application(), page(), small_signal(), test_new_scan_is_used_everywhere_and_saved(), test_without_driver_debug_mode_can_still_connect_the_simulated_device(), test_without_driver_the_panels_are_greyed_out_and_it_says_why(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 136 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 137 - "config"
Cohesion: 0.17
Nodes (7): photon_page(), run_to_end(), test_photon_channel_off_runs_without_an_image(), test_pixels_appear_as_the_point_reaches_them(), test_stop_and_shutdown_end_the_count(), test_tagger_failing_does_not_stop_the_scan(), config()

### Community 140 - "test_step_pulses.py"
Cohesion: 0.10
Nodes (15): DaqError, pulse_ticks(), step_pulses(), Stopped, daq(), FakeTask, names(), test_a_line_the_device_lacks_is_refused_before_anything_is_sent() (+7 more)

### Community 141 - "2. Module dependencies"
Cohesion: 0.20
Nodes (8): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, Quantum Controller — architecture, 1. Build, test and release, Quantum Controller — workflows

### Community 143 - "Robustness"
Cohesion: 0.33
Nodes (5): start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 8. Most of the program logs nothing, Robustness

### Community 145 - "find_devices"
Cohesion: 0.50
Nodes (3): find_devices(), _is_miodaq(), test_package_missing()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1031 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **57 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LightSession` connect `LightSession` to `find_ports`, `Worker`, `coolled.py`, `.__init__`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_mm_widgets.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11052631578947368 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `.__init__`, `miodaq.py`, `pyside6_qtwidgets`, `PhotonPanel`, `DevicePanel`, `SignalTab`, `App`, `gui/app.py`, `ImagingPage`, `WaveformGeneratorPage`, `ConnectPanel`, `get_scan`, `ConnectPanel`, `PlotWidget`, `Outputs`, `DeviceWidgetsPanel`, `ConnectPanel`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `DcPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.14814814814814814 - nodes in this community are weakly interconnected._
- **Why does `Worker` connect `Worker` to `pyside6_qtwidgets`, `miodaq.py`, `DevicePanel`, `LoopbackPanel`, `startup.py`, `ports.py`, `AutoLoader`, `gui/app.py`, `ScopeSession`, `PlotWidget`, `TaggerSession`, `microscope.py`, `LightSession`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `test_ports.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._