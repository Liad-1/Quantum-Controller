# Graph Report - Quantum-Controller  (2026-12-31)

## Corpus Check
- 180 files · ~89,227 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 43 file(s) not represented in the graph (top: .ui 28, (none) 4, .pyi 4)

## Summary
- 2795 nodes · 5703 edges · 154 communities (95 shown, 59 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 347 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `3d5c63c6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- tab.py
- test_waveform_generator_page.py
- DcPanel
- auto_loader.py
- test_signals.py
- startup.py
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
- flipper_demo.py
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
- CoolLEDPage
- SimulatedTagger
- load_config
- loopback_panel.py
- test_app.py
- test_theme_switch.py
- DevicePanel
- ShuttersWidget
- test_settings.py
- PE4000
- test_stop.py
- FakeCore
- TangoStage
- set_quietly
- coolled.py
- lab
- settings.py
- .__init__
- show_error
- test_driver_problem.py
- FocusPanel
- test_inputs.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- device_widgets_panel.py
- UniblitzShutter
- ScanPanel
- steps
- updates
- LiveComparison
- MioDaq
- gui/app.py
- miodaq/page.py
- test_signal_tab.py
- test_scan_axes.py
- build_ui.py
- SimulatedSerial
- theme.py
- FlipperMirrors
- ScopePanel
- outputs_panel.py
- pull_request_template.md
- TimeTaggerPage
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- live_counts.py
- test_first_window.py
- DeviceSession
- GUI
- plot_comparison
- qtbase.py
- tests/conftest.py
- PropertyWidget
- microscope.py
- ReadOnlyLabel
- time
- create_inner_property_widget
- GridPosition
- AutoLoader
- Installing the lab PC runner hook
- LampPanel
- timetagger.py
- SimulatedMFF
- test_stop.py
- unit_panel.py
- debug_page
- .__init__
- reviews
- Worker
- LoadingScreen
- 2. Software workflow
- test_miodaq_analog.py
- coolled/page.py
- property_widget.py
- startup.py
- Flipper
- make_application
- PropertiesPanel
- test_timetagger_page.py
- device_panel.py
- FakeCore
- test_microscope_tab.py
- Relay
- FlipperPage
- test_find_microscope.py
- test_the_page_does_not_wait_for_the_driver
- .__init__
- test_flipper_page.py
- flippers/page.py
- FlipperSession
- Known problems
- LoadingScreen
- finish
- test_pixel_indices.py
- .__init__
- .__init__
- scan_rate
- test_step_pulses.py
- 2. Module dependencies
- _Nothing
- Robustness
- .auto_connect
- config
- Ui_SignalTab
- find_devices
- StringLineEdit
- SimulatedMFF
- find_ports
- ._update_scan_status

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 56 edges
2. `make_application()` - 45 edges
3. `MioDaq` - 34 edges
4. `get_scan()` - 32 edges
5. `show_error()` - 30 edges
6. `PE4000` - 29 edges
7. `Worker` - 28 edges
8. `AutoLoader` - 27 edges
9. `TangoStage` - 27 edges
10. `SimulatedDaq` - 25 edges

## Surprising Connections (you probably didn't know these)
- `2.1 Whole run` --references--> `Application`  [INFERRED]
  docs/workflows.md → app/app.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2. Module dependencies` --references--> `TE2000Hub`  [INFERRED]
  docs/architecture.md → app/hardware/microscope.py
- `2.2 Start-up port scan` --references--> `LoadingScreen`  [INFERRED]
  docs/workflows.md → app/gui/loading_screen.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (154 total, 59 thin omitted)

### Community 0 - "tab.py"
Cohesion: 0.06
Nodes (10): ShutterPanel, MicroscopeTab, FilterBlock, Instrument, Nosepiece, OpticalPath, PerfectFocus, SerialPort (+2 more)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.19
Nodes (13): connect(), test_a_channel_can_send_a_scan(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine(), test_debug_mode_plays_the_configured_signal(), test_digital_line_is_set_at_once(), test_output_plays_and_locks_everything_but_stop() (+5 more)

### Community 2 - "DcPanel"
Cohesion: 0.15
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "auto_loader.py"
Cohesion: 0.07
Nodes (20): identify(), Supported, find_flippers(), serial_on(), can_ask(), _description(), _device_ids(), list_ports() (+12 more)

### Community 4 - "test_signals.py"
Cohesion: 0.05
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 5 - "startup.py"
Cohesion: 0.15
Nodes (7): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel(), window()

### Community 6 - "test_mm_widgets.py"
Cohesion: 0.10
Nodes (5): core(), Shutter, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), Turret

### Community 8 - "test_imaging.py"
Cohesion: 0.09
Nodes (29): connect_simulated(), long_signal(), run_to_end(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero() (+21 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.15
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
Cohesion: 0.15
Nodes (4): _check_trigger(), TimeTaggerDevice, test_pixels_are_counted_from_each_pulse_on(), test_real_driver_calls()

### Community 21 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 22 - "get_scan"
Cohesion: 0.15
Nodes (16): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, lines(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check(), test_both_axes_beyond_the_limit_are_reported(), test_coordinates_are_the_pixels_in_um() (+8 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.11
Nodes (8): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), main()

### Community 25 - "numpy"
Cohesion: 0.26
Nodes (12): analyze(), clarity_word(), format_table(), record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain(), test_gain_and_offset_of_each_channel(), test_noise_and_signal_to_noise() (+4 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 29 - "LightSession"
Cohesion: 0.11
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 30 - "App"
Cohesion: 0.11
Nodes (3): App, job(), Worker

### Community 31 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 33 - "SimulatedTagger"
Cohesion: 0.13
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (19): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+11 more)

### Community 35 - "loopback_panel.py"
Cohesion: 0.20
Nodes (3): _timer(), Ui_LoopbackPanel, wiring()

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (13): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+5 more)

### Community 37 - "test_theme_switch.py"
Cohesion: 0.12
Nodes (8): plot_ao_outputs(), plot_beam_path(), load_choice(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 40 - "test_settings.py"
Cohesion: 0.14
Nodes (13): apply_settings(), save_setting(), SettingsError, template(), defaults(), test_bad_settings_are_reported_and_not_used(), test_first_start_writes_a_file_that_changes_nothing(), test_from_source_only_the_saved_scan_is_used() (+5 more)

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
Cohesion: 0.07
Nodes (5): FakeTango, main(), MMPort, TangoError, TangoStage

### Community 46 - "set_quietly"
Cohesion: 0.21
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 47 - "coolled.py"
Cohesion: 0.11
Nodes (12): Channel, open_pe4000(), parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer() (+4 more)

### Community 48 - "lab"
Cohesion: 0.09
Nodes (6): _serial_core(), Microscope, test_the_two_cores_take_turns(), light(), scope(), lab()

### Community 49 - "settings.py"
Cohesion: 0.14
Nodes (9): apply_saved_scan(), _exposure(), _input_pair(), _not_negative(), _number(), _pair(), _positive_pair(), _range() (+1 more)

### Community 51 - "show_error"
Cohesion: 0.08
Nodes (6): show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 52 - "test_driver_problem.py"
Cohesion: 0.17
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 54 - "test_inputs.py"
Cohesion: 0.12
Nodes (10): ChannelResult, LoopbackResult, run_loopback(), ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_inputs_follow_the_setting() (+2 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.21
Nodes (13): connect(), page(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected() (+5 more)

### Community 56 - "QWidget"
Cohesion: 0.13
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

### Community 58 - "device_widgets_panel.py"
Cohesion: 0.19
Nodes (5): DeviceWidgetsPanel, _property_widget(), factory(), turrets_panel(), Ui_DeviceWidgetsPanel

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "MioDaq"
Cohesion: 0.07
Nodes (10): _check_ao(), _check_line(), _check_waveform(), DeviceLost, MioDaq, _short(), 2.4 Measurement branches, daq() (+2 more)

### Community 65 - "gui/app.py"
Cohesion: 0.10
Nodes (5): DevicesTab, SelectorTab, ThemeSwitch, Ui_MainWindow, Ui_SelectorTab

### Community 67 - "test_signal_tab.py"
Cohesion: 0.19
Nodes (9): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), test_signal_parameters_must_be_finite(), test_time_window_must_be_positive() (+1 more)

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (9): from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel(), test_labels_name_the_channel() (+1 more)

### Community 71 - "build_ui.py"
Cohesion: 0.32
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 72 - "SimulatedSerial"
Cohesion: 0.21
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "theme.py"
Cohesion: 0.09
Nodes (13): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+5 more)

### Community 75 - "FlipperMirrors"
Cohesion: 0.16
Nodes (9): FlipperMirrors, MirrorState, test_move_one_mirror(), test_one_that_cannot_be_opened_does_not_stop_the_others(), test_one_that_is_unplugged(), test_pylablib_loads_without_numba_and_pyqt5(), test_scan_again_keeps_adds_and_removes(), test_scan_connects_all_without_moving_them() (+1 more)

### Community 82 - "ScopeSession"
Cohesion: 0.07
Nodes (8): _describe(), ScopeSession, job(), failed(), show_error(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 84 - "test_first_window.py"
Cohesion: 0.14
Nodes (7): test_pressing_x_ends_the_program(), pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console()

### Community 87 - "plot_comparison"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "qtbase.py"
Cohesion: 0.07
Nodes (9): follow_theme(), PlotCanvas, PlotWidget, print_colors(), swap_colors(), plot(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white() (+1 more)

### Community 89 - "tests/conftest.py"
Cohesion: 0.17
Nodes (6): _hardware_folder(), no_real_ports_are_asked(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 91 - "microscope.py"
Cohesion: 0.09
Nodes (10): ask_microscope(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), serial_core(), start_mm() (+2 more)

### Community 93 - "time"
Cohesion: 0.07
Nodes (26): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+18 more)

### Community 94 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 96 - "AutoLoader"
Cohesion: 0.06
Nodes (19): AutoLoader, done(), failed(), DeviceCheck, LoadingScreen, ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on() (+11 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "LampPanel"
Cohesion: 0.18
Nodes (4): range_text(), set_choices(), LampPanel, Ui_LampPanel

### Community 99 - "timetagger.py"
Cohesion: 0.22
Nodes (5): _open(), set_pulse_trigger(), _library(), list_taggers(), open_tagger()

### Community 100 - "SimulatedMFF"
Cohesion: 0.13
Nodes (4): SimulatedMFF, _Info, plugged(), rig()

### Community 103 - "debug_page"
Cohesion: 0.29
Nodes (3): debug_page(), page(), real_page()

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 110 - "2. Software workflow"
Cohesion: 0.20
Nodes (7): 1. Build, test and release, 2.1 Whole run, 2.3 General loop, 2.5 Exit, 2.6 Threads over time, 2. Software workflow, Quantum Controller — workflows

### Community 111 - "test_miodaq_analog.py"
Cohesion: 0.12
Nodes (11): test_a_slow_search_keeps_the_window_responsive(), slow(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset() (+3 more)

### Community 112 - "coolled/page.py"
Cohesion: 0.18
Nodes (3): AllPanel, LightPanel, Ui_CoolLEDAllPanel

### Community 114 - "startup.py"
Cohesion: 0.15
Nodes (7): _end_process(), leave(), check_settings(), parse_args(), set_class_icon(), test_debug_option(), test_a_stuck_driver_does_not_keep_the_program_running()

### Community 116 - "make_application"
Cohesion: 0.16
Nodes (11): App, make_application(), read_settings(), make_window(), make(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_new_scan_is_used_everywhere_and_saved(), test_photon_channels_are_listed_and_saved() (+3 more)

### Community 117 - "PropertiesPanel"
Cohesion: 0.19
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.13
Nodes (18): choose_second(), connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting() (+10 more)

### Community 120 - "FakeCore"
Cohesion: 0.08
Nodes (7): Focus, PFSOffset, ZStage, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 121 - "test_microscope_tab.py"
Cohesion: 0.16
Nodes (5): test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub()

### Community 123 - "FlipperPage"
Cohesion: 0.15
Nodes (5): FlipperPage, Ui_FlipperPage, page(), test_shutdown_frees_mirrors_a_scan_is_still_opening(), test_simulated_mirrors_do_not_count_as_available()

### Community 126 - "test_find_microscope.py"
Cohesion: 0.29
Nodes (4): find_microscope(), test_no_microscope(), test_the_answer(), test_the_ports_are_asked_until_it_answers()

### Community 129 - "test_flipper_page.py"
Cohesion: 0.30
Nodes (8): button(), scan(), test_a_mirror_flipped_by_hand_shows_up(), test_a_scan_that_fails(), test_lists_every_mirror_with_its_state(), test_scan_again(), test_startup_reports_once_each(), test_the_button_flips_only_its_mirror()

### Community 130 - "flippers/page.py"
Cohesion: 0.11
Nodes (4): MirrorPanel, device_icon(), icon(), Ui_FlipperMirrorPanel

### Community 132 - "Known problems"
Cohesion: 0.18
Nodes (11): 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 16. The app and the hardware tests can still disturb each other, 2. Focus has no limit set in the app, Fix first, Known problems (+3 more)

### Community 133 - "LoadingScreen"
Cohesion: 0.16
Nodes (3): Application, MainWindow, main()

### Community 134 - "finish"
Cohesion: 0.38
Nodes (5): finish(), ni_device(), test_failed_device_does_not_fall_back_in_normal_mode(), test_no_simulated_device_in_normal_mode(), test_only_miodaqs_are_listed()

### Community 136 - "test_pixel_indices.py"
Cohesion: 0.15
Nodes (8): find_steps(), pixel_indices(), Micro-Manager drivers, test_an_axis_of_one_pixel(), test_every_pixel_of_the_default_scan_once(), test_line_scan_stays_on_one_row(), test_order_of_the_pixels(), visit_order()

### Community 139 - "scan_rate"
Cohesion: 0.40
Nodes (3): scan_rate(), test_build_waveform_shape(), test_empty_time_window_shows_the_whole_signal()

### Community 140 - "test_step_pulses.py"
Cohesion: 0.10
Nodes (14): DaqError, pulse_ticks(), step_pulses(), Stopped, daq(), FakeTask, names(), test_a_pulse_where_an_output_changes() (+6 more)

### Community 141 - "2. Module dependencies"
Cohesion: 0.25
Nodes (6): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope, light source and flipper mirrors, 2. Module dependencies, Quantum Controller — architecture

### Community 143 - "Robustness"
Cohesion: 0.22
Nodes (6): start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 7. A lost Time Tagger still shows as connected, 8. Most of the program logs nothing, Robustness

### Community 146 - "config"
Cohesion: 0.12
Nodes (9): page(), photon_page(), small_signal(), test_pixels_appear_as_the_point_reaches_them(), test_stop_and_shutdown_end_the_count(), test_without_driver_debug_mode_can_still_connect_the_simulated_device(), test_without_driver_the_panels_are_greyed_out_and_it_says_why(), config() (+1 more)

### Community 148 - "find_devices"
Cohesion: 0.50
Nodes (3): find_devices(), _is_miodaq(), test_package_missing()

### Community 152 - "SimulatedMFF"
Cohesion: 0.22
Nodes (3): main(), open_mff(), SimulatedMFF

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1098 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **59 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `._update_scan_status` to `tab.py`, `flippers/page.py`, `test_signals.py`, `PhotonPanel`, `test_pixel_indices.py`, `SignalTab`, `flipper_demo.py`, `ConnectPanel`, `get_scan`, `ConnectPanel`, `SimulatedMFF`, `ConnectPanel`, `test_theme_switch.py`, `DevicePanel`, `.__init__`, `device_widgets_panel.py`, `ScanPanel`, `gui/app.py`, `miodaq/page.py`, `pyside6_qtwidgets`, `qtbase.py`, `LampPanel`, `.__init__`, `device_panel.py`, `FlipperPage`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06161616161616162 - nodes in this community are weakly interconnected._
- **Why does `TangoStage` connect `TangoStage` to `microscope.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `DcPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.14814814814814814 - nodes in this community are weakly interconnected._
- **Why does `DevicePropertyTable` connect `DevicePropertyTable` to `property_widget.py`, `PropertyWidget`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `auto_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06972789115646258 - nodes in this community are weakly interconnected._