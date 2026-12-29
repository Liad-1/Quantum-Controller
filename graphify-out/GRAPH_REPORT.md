# Graph Report - Quantum-Controller  (2026-12-29)

## Corpus Check
- 169 files · ~83,030 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 41 file(s) not represented in the graph (top: .ui 26, (none) 4, .pyi 4)

## Summary
- 2578 nodes · 5211 edges · 152 communities (87 shown, 65 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 292 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `8c08eca5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ._update_scan_status
- test_waveform_generator_page.py
- DcPanel
- ports.py
- test_signals.py
- MainWindow
- test_mm_widgets.py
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
- test_microscope_tab.py
- SimulatedTagger
- load_config
- .__init__
- test_app.py
- qtbase.py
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
- SettingsPanel
- settings.py
- test_scan_axes.py
- FakeCore
- SimulatedSerial
- theme.py
- instruments.py
- tests/conftest.py
- make_application
- pull_request_template.md
- miodaq.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- WaveformGeneratorPage
- test_signal_tab.py
- axis_channels
- GUI
- compare.py
- PlotWidget
- gui/conftest.py
- ScanPanel
- test_session_wait_abandons_the_callback
- ReadOnlyLabel
- time
- create_inner_property_widget
- GridPosition
- test_auto_loader.py
- Installing the lab PC runner hook
- test_main.py
- timetagger.py
- tab.py
- test_stop.py
- coolled/page.py
- test_first_window.py
- build_ui.py
- Ui_DevicePanel
- reviews
- Worker
- Marzhauser/test.py
- AutoLoader
- MMPort
- .write
- LabeledSlider
- pathlib
- Relay
- debug_page
- PropertiesPanel
- test_timetagger_page.py
- finish
- scan_rate
- live_counts.py
- coolled.py
- microscope.py
- DeviceCheck
- set_status
- 2. Module dependencies
- Ui_SignalTab
- test_the_page_does_not_wait_for_the_driver
- Known problems
- LoadingScreen
- test_pixels_are_counted_from_each_pulse_on
- FakeTango
- config
- .open
- leave
- test_step_pulses.py
- TE2000Hub
- StringLineEdit
- .do
- Ui_DcPanel
- .auto_connect
- ThemeSwitch
- DevicesTab
- unload_all
- page
- test_shutdown_while_connecting_frees_the_tagger

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 45 edges
2. `make_application()` - 38 edges
3. `MioDaq` - 34 edges
4. `get_scan()` - 31 edges
5. `PE4000` - 29 edges
6. `show_error()` - 29 edges
7. `TangoStage` - 27 edges
8. `ScopeSession` - 26 edges
9. `SimulatedDaq` - 25 edges
10. `Worker` - 24 edges

## Surprising Connections (you probably didn't know these)
- `2.1 Whole run` --references--> `Application`  [INFERRED]
  docs/workflows.md → app/app.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2.2 Start-up port scan` --references--> `AutoLoader`  [INFERRED]
  docs/workflows.md → app/gui/auto_loader.py
- `2.2 Start-up port scan` --references--> `LoadingScreen`  [INFERRED]
  docs/workflows.md → app/gui/loading_screen.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (152 total, 65 thin omitted)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.18
Nodes (13): connect(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine(), test_debug_mode_plays_the_configured_signal(), test_digital_line_is_set_at_once() (+5 more)

### Community 3 - "ports.py"
Cohesion: 0.09
Nodes (14): identify(), Supported, _description(), _device_ids(), list_ports(), Port, _PropertyKey, _reported_name() (+6 more)

### Community 4 - "test_signals.py"
Cohesion: 0.06
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 5 - "MainWindow"
Cohesion: 0.16
Nodes (3): Application, MainWindow, main()

### Community 6 - "test_mm_widgets.py"
Cohesion: 0.06
Nodes (8): device_icon(), icon(), ShuttersWidget, core(), Shutter, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), Turret

### Community 7 - "PhotonPanel"
Cohesion: 0.08
Nodes (9): PhotonPanel, Ui_PhotonPanel, find_steps(), pixel_indices(), test_an_axis_of_one_pixel(), test_every_pixel_of_the_default_scan_once(), test_line_scan_stays_on_one_row(), test_order_of_the_pixels() (+1 more)

### Community 8 - "test_imaging.py"
Cohesion: 0.08
Nodes (33): connect_simulated(), long_signal(), page(), photon_page(), run_to_end(), small_signal(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_axes_are_labelled_with_their_channel() (+25 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.14
Nodes (5): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed(), test_a_line_the_device_lacks_is_refused_before_anything_is_sent()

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

### Community 20 - "TimeTaggerDevice"
Cohesion: 0.18
Nodes (4): _check_trigger(), _library(), TimeTaggerDevice, test_real_driver_calls()

### Community 21 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 22 - "get_scan"
Cohesion: 0.17
Nodes (16): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, lines(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check(), test_both_axes_beyond_the_limit_are_reported(), test_coordinates_are_the_pixels_in_um() (+8 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "numpy"
Cohesion: 0.18
Nodes (16): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), test_loopback_results_name_the_inputs(), record() (+8 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 31 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 32 - "test_microscope_tab.py"
Cohesion: 0.14
Nodes (6): tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub()

### Community 33 - "SimulatedTagger"
Cohesion: 0.13
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (17): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+9 more)

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (13): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+5 more)

### Community 37 - "qtbase.py"
Cohesion: 0.07
Nodes (10): show_error(), plot_ao_outputs(), plot_beam_path(), load_choice(), Micro-Manager drivers, test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system() (+2 more)

### Community 40 - "test_settings.py"
Cohesion: 0.13
Nodes (15): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_photon_channels_are_listed_and_saved(), defaults(), test_bad_settings_are_reported_and_not_used() (+7 more)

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
Cohesion: 0.24
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 47 - "coolled.py"
Cohesion: 0.11
Nodes (12): Channel, open_pe4000(), parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer() (+4 more)

### Community 52 - "DeviceSession"
Cohesion: 0.07
Nodes (13): DeviceSession, driver_problem(), start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 7. A lost Time Tagger still shows as connected, 8. Most of the program logs nothing, Robustness (+5 more)

### Community 54 - "test_inputs.py"
Cohesion: 0.16
Nodes (7): ai_channels(), test_channel_counts(), FakeChannels, FakeTask, test_default_inputs(), test_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 55 - "test_coolled_page.py"
Cohesion: 0.21
Nodes (13): connect(), page(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected() (+5 more)

### Community 56 - "QWidget"
Cohesion: 0.13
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
Cohesion: 0.08
Nodes (7): _check_ao(), _check_line(), _check_waveform(), MioDaq, daq(), _sweep(), test_noise()

### Community 65 - ".__init__"
Cohesion: 0.10
Nodes (4): SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 67 - "settings.py"
Cohesion: 0.15
Nodes (8): apply_saved_scan(), _exposure(), _input_pair(), _not_negative(), _number(), _pair(), _positive_pair(), _range()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.19
Nodes (8): from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_labels_name_the_channel(), test_values_go_to_the_channels_of_their_axes()

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 72 - "SimulatedSerial"
Cohesion: 0.21
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "theme.py"
Cohesion: 0.16
Nodes (9): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+1 more)

### Community 75 - "instruments.py"
Cohesion: 0.21
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 76 - "tests/conftest.py"
Cohesion: 0.24
Nodes (5): _hardware_folder(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 77 - "make_application"
Cohesion: 0.13
Nodes (12): App, check_settings(), make_application(), parse_args(), set_class_icon(), make_window(), make(), test_debug_option() (+4 more)

### Community 79 - "miodaq.py"
Cohesion: 0.10
Nodes (9): DeviceLost, find_devices(), _is_miodaq(), open_device(), _short(), _valid_correlation(), 2.4 Measurement branches, main() (+1 more)

### Community 82 - "ScopeSession"
Cohesion: 0.16
Nodes (3): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors()

### Community 84 - "test_signal_tab.py"
Cohesion: 0.19
Nodes (9): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), test_signal_parameters_must_be_finite(), test_time_window_must_be_positive() (+1 more)

### Community 85 - "axis_channels"
Cohesion: 0.20
Nodes (3): wiring(), axis_channels(), test_each_axis_takes_its_default_or_the_next_free_channel()

### Community 87 - "compare.py"
Cohesion: 0.22
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotWidget"
Cohesion: 0.17
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 89 - "gui/conftest.py"
Cohesion: 0.18
Nodes (4): driver_problem(), errors(), scan_file(), theme_file()

### Community 93 - "time"
Cohesion: 0.07
Nodes (26): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+18 more)

### Community 94 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 96 - "test_auto_loader.py"
Cohesion: 0.19
Nodes (11): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+3 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "test_main.py"
Cohesion: 0.15
Nodes (7): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel(), window()

### Community 99 - "timetagger.py"
Cohesion: 0.10
Nodes (5): PlotWidget, TimeTaggerPage, Ui_TimeTaggerPage, list_taggers(), open_tagger()

### Community 100 - "tab.py"
Cohesion: 0.11
Nodes (6): _property_widget(), turrets_panel(), ShutterPanel, MicroscopeTab, Ui_MicroscopeTab, Ui_ShutterPanel

### Community 101 - "test_stop.py"
Cohesion: 0.11
Nodes (5): _serial_core(), overlaps(), Overlaps, test_the_two_cores_take_turns(), light()

### Community 102 - "coolled/page.py"
Cohesion: 0.06
Nodes (13): AllPanel, LightPanel, set_quietly(), ChannelPanel, _note(), OutputsPanel, CoolLEDPage, UnitPanel (+5 more)

### Community 103 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 104 - "build_ui.py"
Cohesion: 0.32
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 114 - "pathlib"
Cohesion: 0.29
Nodes (3): test_pressing_x_ends_the_program(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console()

### Community 116 - "debug_page"
Cohesion: 0.29
Nodes (3): debug_page(), page(), real_page()

### Community 117 - "PropertiesPanel"
Cohesion: 0.11
Nodes (4): ScopePanel, _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.19
Nodes (14): choose_second(), connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts() (+6 more)

### Community 119 - "finish"
Cohesion: 0.38
Nodes (5): finish(), ni_device(), test_failed_device_does_not_fall_back_in_normal_mode(), test_no_simulated_device_in_normal_mode(), test_only_miodaqs_are_listed()

### Community 120 - "scan_rate"
Cohesion: 0.40
Nodes (3): scan_rate(), test_build_waveform_shape(), test_empty_time_window_shows_the_whole_signal()

### Community 123 - "microscope.py"
Cohesion: 0.15
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 128 - "set_status"
Cohesion: 0.10
Nodes (8): range_text(), set_choices(), FocusPanel, LampPanel, show_error(), set_status(), Ui_FocusPanel, Ui_LampPanel

### Community 129 - "2. Module dependencies"
Cohesion: 0.13
Nodes (10): 1. Package overview, Quantum Controller — architecture, 1. Build, test and release, 2.1 Whole run, 2.2 Start-up port scan, 2.3 General loop, 2.5 Exit, 2.6 Threads over time (+2 more)

### Community 132 - "Known problems"
Cohesion: 0.14
Nodes (13): SerialPort, 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 16. The app and the hardware tests can still disturb each other, 2. Focus has no limit set in the app, Fix first (+5 more)

### Community 137 - "config"
Cohesion: 0.25
Nodes (4): test_pixels_appear_as_the_point_reaches_them(), test_stop_and_shutdown_end_the_count(), config(), scan_config()

### Community 139 - "leave"
Cohesion: 0.33
Nodes (3): _end_process(), leave(), test_a_stuck_driver_does_not_keep_the_program_running()

### Community 140 - "test_step_pulses.py"
Cohesion: 0.10
Nodes (14): DaqError, pulse_ticks(), step_pulses(), Stopped, daq(), FakeTask, names(), test_a_pulse_where_an_output_changes() (+6 more)

### Community 141 - "TE2000Hub"
Cohesion: 0.33
Nodes (5): TE2000Hub, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies

### Community 143 - ".do"
Cohesion: 0.40
Nodes (3): failed(), failed(), show_error()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1014 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `._update_scan_status`, `timetagger.py`, `pyside6_qtwidgets`, `qtbase.py`, `tab.py`, `PhotonPanel`, `DeviceWidgetsPanel`, `DevicePanel`, `test_signals.py`, `SignalTab`, `ImagingPage`, `DevicesTab`, `WaveformGeneratorPage`, `ConnectPanel`, `ConnectPanel`, `ScanPanel`, `ConnectPanel`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ports.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08888888888888889 - nodes in this community are weakly interconnected._
- **Why does `PropertyWidget` connect `PropertyWidget` to `tab.py`, `DevicePropertyTable`, `property_widget.py`, `QWidget`, `create_inner_property_widget`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05734767025089606 - nodes in this community are weakly interconnected._
- **Why does `make_application()` connect `make_application` to `test_auto_loader.py`, `test_microscope_tab.py`, `test_waveform_generator_page.py`, `test_the_page_does_not_wait_for_the_driver`, `test_app.py`, `LoadingScreen`, `test_mm_widgets.py`, `test_imaging.py`, `theme.py`, `ScopeSession`, `test_signal_tab.py`, `debug_page`, `test_timetagger_page.py`, `test_coolled_page.py`, `page`, `test_session_wait_abandons_the_callback`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `test_mm_widgets.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05920444033302498 - nodes in this community are weakly interconnected._