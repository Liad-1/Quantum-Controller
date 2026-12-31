# Graph Report - Quantum-Controller  (2026-12-31)

## Corpus Check
- 180 files · ~88,826 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 43 file(s) not represented in the graph (top: .ui 28, (none) 4, .pyi 4)

## Summary
- 2779 nodes · 5653 edges · 144 communities (90 shown, 54 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 352 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `4f6ce98c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- instruments.py
- test_waveform_generator_page.py
- DcPanel
- flipper.py
- test_signals.py
- startup.py
- test_mm_widgets.py
- PhotonPanel
- test_imaging.py
- LoopbackPanel
- microscope/base.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- TRANSFER view ("Sent vs received")
- tests
- DevicePropertyTable
- flipper_demo.py
- TimeTaggerDevice
- test_ports.py
- get_scan
- ConnectPanel
- analog/conftest.py
- numpy
- TaggerSession
- build
- env
- LightSession
- App
- unit_panel.py
- SimulatedTagger
- load_config
- qtbase.py
- test_app.py
- set_quietly
- DevicePanel
- ._try_update_from_core
- test_settings.py
- PE4000
- test_stop.py
- FakeCore
- TangoStage
- imaging/page.py
- coolled.py
- coolled.py
- settings.py
- FocusPanel
- show_error
- DeviceSession
- Microscope
- test_inputs.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- device_widgets_panel.py
- UniblitzShutter
- set_status
- steps
- updates
- LiveComparison
- MioDaq
- gui/app.py
- DeviceWidgetsPanel
- Instrument
- test_scan_axes.py
- ZStage
- SimulatedSerial
- theme.py
- FlipperMirrors
- test_auto_loader.py
- WavePreviewTab
- pull_request_template.md
- test_microscope_tab.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- test_first_window.py
- SettingsPanel
- GUI
- plot_comparison
- PlotCanvas
- tests/conftest.py
- .__init__
- microscope.py
- ReadOnlyLabel
- time
- create_inner_property_widget
- GridPosition
- AutoLoader
- Installing the lab PC runner hook
- shutter_panel.py
- timetagger.py
- SimulatedMFF
- test_stop.py
- .write
- test_flipper.py
- outputs_panel.py
- reviews
- ScopePanel
- test_startup_needs_the_hub
- 2. Software workflow
- test_miodaq_analog.py
- coolled/page.py
- property_widget.py
- test_theme_switch.py
- Flipper
- make_application
- PropertiesPanel
- test_timetagger_page.py
- lab
- FakeCore
- FakeTango
- Relay
- PPropValueWidget
- Marzhauser/test.py
- .__init__
- MicroscopeTab
- test_flipper_page.py
- ._update_scan_status
- FlipperSession
- Smaller issues
- LoadingScreen
- MMPort
- test_step_pulses.py
- DeviceCheck
- LoadingScreen
- .__init__
- test_wave_preview_tab.py
- StringLineEdit
- TimeTaggerPage
- SimulatedMFF

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 56 edges
2. `make_application()` - 42 edges
3. `get_scan()` - 37 edges
4. `MioDaq` - 35 edges
5. `PE4000` - 29 edges
6. `Worker` - 28 edges
7. `show_error()` - 28 edges
8. `TangoStage` - 27 edges
9. `ScopeSession` - 26 edges
10. `AutoLoader` - 26 edges

## Surprising Connections (you probably didn't know these)
- `2.1 Whole run` --references--> `Application`  [INFERRED]
  docs/workflows.md → app/app.py
- `21. The app and the hardware tests can still disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `9. Two open copies of the app disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `14. Scan settings are not checked completely` --references--> `check_settings()`  [INFERRED]
  PROBLEMS.md → app/gui/startup.py
- `16. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (144 total, 54 thin omitted)

### Community 0 - "instruments.py"
Cohesion: 0.15
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.09
Nodes (19): scan_rate(), connect(), finish(), ni_device(), page(), real_page(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive() (+11 more)

### Community 2 - "DcPanel"
Cohesion: 0.15
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "flipper.py"
Cohesion: 0.16
Nodes (9): _description(), _device_ids(), list_ports(), _PropertyKey, _reported_name(), _serialcomm(), _usb_name(), _value() (+1 more)

### Community 4 - "test_signals.py"
Cohesion: 0.06
Nodes (16): ChannelPanel, Outputs, Ui_ChannelPanel, loop_samples(), make_signal(), make_wave(), test_changing_a_scan_signal_leaves_the_scan_alone(), test_constant_signals() (+8 more)

### Community 5 - "startup.py"
Cohesion: 0.08
Nodes (9): Worker, FakeApp, FakeLoader, test_a_stuck_driver_does_not_keep_the_program_running(), test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel() (+1 more)

### Community 6 - "test_mm_widgets.py"
Cohesion: 0.06
Nodes (8): device_icon(), icon(), ShuttersWidget, core(), Shutter, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), Turret

### Community 7 - "PhotonPanel"
Cohesion: 0.08
Nodes (9): PhotonPanel, Ui_PhotonPanel, find_steps(), pixel_indices(), test_an_axis_of_one_pixel(), test_every_pixel_of_the_default_scan_once(), test_line_scan_stays_on_one_row(), test_order_of_the_pixels() (+1 more)

### Community 8 - "test_imaging.py"
Cohesion: 0.08
Nodes (29): connect_simulated(), long_signal(), page(), photon_page(), run_to_end(), small_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out() (+21 more)

### Community 10 - "microscope/base.py"
Cohesion: 0.19
Nodes (4): range_text(), set_choices(), LampPanel, Ui_LampPanel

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

### Community 20 - "TimeTaggerDevice"
Cohesion: 0.16
Nodes (3): TimeTaggerDevice, test_pixels_are_counted_from_each_pulse_on(), test_real_driver_calls()

### Community 21 - "test_ports.py"
Cohesion: 0.17
Nodes (6): identify(), Port, 2.2 Start-up port scan, test_identify(), test_only_rs232_ports_are_asked(), test_this_pc_can_be_listed()

### Community 22 - "get_scan"
Cohesion: 0.17
Nodes (16): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, lines(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check(), test_both_axes_beyond_the_limit_are_reported(), test_coordinates_are_the_pixels_in_um() (+8 more)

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
Cohesion: 0.11
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 33 - "SimulatedTagger"
Cohesion: 0.13
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (19): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+11 more)

### Community 35 - "qtbase.py"
Cohesion: 0.06
Nodes (6): Supported, WaveformGeneratorPage, find_devices(), _is_miodaq(), plot_wave(), Micro-Manager drivers

### Community 36 - "test_app.py"
Cohesion: 0.08
Nodes (11): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument(), test_startup_check_reports_every_device() (+3 more)

### Community 37 - "set_quietly"
Cohesion: 0.20
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 38 - "DevicePanel"
Cohesion: 0.05
Nodes (13): ConnectPanel, done(), failed(), DevicePanel, connect(), ConnectPanel, done(), failed() (+5 more)

### Community 40 - "test_settings.py"
Cohesion: 0.11
Nodes (18): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_pressing_x_ends_the_program(), test_exposure_time_per_pixel_sets_the_rate_and_is_saved(), test_photon_channels_are_listed_and_saved() (+10 more)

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

### Community 47 - "coolled.py"
Cohesion: 0.11
Nodes (12): Channel, open_pe4000(), parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer() (+4 more)

### Community 48 - "coolled.py"
Cohesion: 0.18
Nodes (5): find_ports(), _port_present(), _serial_core(), test_the_two_cores_take_turns(), light()

### Community 49 - "settings.py"
Cohesion: 0.12
Nodes (8): apply_saved_scan(), _exposure(), _input_pair(), _number(), _pair(), _positive_pair(), _range(), _trigger()

### Community 52 - "DeviceSession"
Cohesion: 0.05
Nodes (25): DeviceSession, driver_problem(), open_device(), start_log(), 10. Lost photon counts are not reported, 11. Most of the program logs nothing, 12. Only the mioDAQ is tested on real hardware, 13. CI does not check the versions of the lab PC's packages (+17 more)

### Community 53 - "Microscope"
Cohesion: 0.14
Nodes (4): Microscope, FakeCore, test_a_failure_in_one_does_not_skip_the_other(), test_closes_the_shutter_and_turns_the_lamp_off()

### Community 54 - "test_inputs.py"
Cohesion: 0.13
Nodes (9): run_loopback(), ai_channels(), test_channel_counts(), FakeChannels, FakeTask, test_default_inputs(), test_inputs_follow_the_setting(), test_loopback_results_name_the_inputs() (+1 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.23
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

### Community 58 - "device_widgets_panel.py"
Cohesion: 0.11
Nodes (3): _property_widget(), turrets_panel(), PropertyWidget

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "set_status"
Cohesion: 0.20
Nodes (3): ScanPanel, set_status(), Ui_ScanPanel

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
Cohesion: 0.08
Nodes (6): DevicesTab, SelectorTab, ThemeSwitch, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 66 - "DeviceWidgetsPanel"
Cohesion: 0.23
Nodes (3): DeviceWidgetsPanel, factory(), Ui_DeviceWidgetsPanel

### Community 69 - "test_scan_axes.py"
Cohesion: 0.12
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 72 - "SimulatedSerial"
Cohesion: 0.21
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 74 - "theme.py"
Cohesion: 0.09
Nodes (13): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+5 more)

### Community 75 - "FlipperMirrors"
Cohesion: 0.24
Nodes (7): FlipperMirrors, MirrorState, test_move_one_mirror(), test_one_that_cannot_be_opened_does_not_stop_the_others(), test_scan_again_keeps_adds_and_removes(), test_scan_connects_all_without_moving_them(), test_the_old_position_just_after_a_move_is_not_shown()

### Community 76 - "test_auto_loader.py"
Cohesion: 0.18
Nodes (13): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+5 more)

### Community 77 - "WavePreviewTab"
Cohesion: 0.22
Nodes (4): Ui_WavePreviewTab, WavePreviewTab, make_tab(), make()

### Community 79 - "test_microscope_tab.py"
Cohesion: 0.15
Nodes (8): FakeScope, loaded_core(), tab(), test_closing_makes_the_microscope_safe_before_unloading(), test_closing_unloads_even_if_making_safe_fails(), test_closing_while_connecting_makes_it_safe_too(), test_connect_failure_is_reported(), test_disconnecting_leaves_the_shutter_and_lamp_alone()

### Community 82 - "ScopeSession"
Cohesion: 0.16
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 84 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 87 - "plot_comparison"
Cohesion: 0.22
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotCanvas"
Cohesion: 0.17
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 89 - "tests/conftest.py"
Cohesion: 0.17
Nodes (6): _hardware_folder(), no_real_ports_are_asked(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 91 - "microscope.py"
Cohesion: 0.08
Nodes (18): _describe(), job(), ask_microscope(), can_ask(), _check_config(), connect(), find_microscope(), find_mm() (+10 more)

### Community 93 - "time"
Cohesion: 0.05
Nodes (33): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+25 more)

### Community 96 - "AutoLoader"
Cohesion: 0.16
Nodes (4): AutoLoader, done(), failed(), ask()

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 99 - "timetagger.py"
Cohesion: 0.18
Nodes (7): _open(), set_pulse_trigger(), _check_trigger(), _library(), list_taggers(), open_tagger(), 3. A former pulse channel keeps its high trigger level

### Community 100 - "SimulatedMFF"
Cohesion: 0.17
Nodes (3): SimulatedMFF, _Info, rig()

### Community 103 - "test_flipper.py"
Cohesion: 0.22
Nodes (4): find_flippers(), test_finds_only_flippers_each_once(), test_one_that_is_unplugged(), test_pylablib_loads_without_numba_and_pyqt5()

### Community 104 - "outputs_panel.py"
Cohesion: 0.17
Nodes (3): LightPanel, OutputsPanel, Ui_CoolLEDOutputsPanel

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 109 - "test_startup_needs_the_hub"
Cohesion: 0.22
Nodes (4): test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_button_shows_the_state_and_switches_it(), test_startup_needs_the_hub()

### Community 110 - "2. Software workflow"
Cohesion: 0.11
Nodes (13): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope, light source and flipper mirrors, 2. Module dependencies, Quantum Controller — architecture, 1. Build, test and release, 2.1 Whole run (+5 more)

### Community 111 - "test_miodaq_analog.py"
Cohesion: 0.16
Nodes (9): slow(), _analyze_sine(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform() (+1 more)

### Community 114 - "test_theme_switch.py"
Cohesion: 0.10
Nodes (10): PlotWidget, load_choice(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system() (+2 more)

### Community 115 - "Flipper"
Cohesion: 0.11
Nodes (5): Flipper, _Nothing, open_mff(), serial_on(), without_numba()

### Community 116 - "make_application"
Cohesion: 0.14
Nodes (14): App, make_application(), make_window(), make(), page(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_new_scan_is_used_everywhere_and_saved(), test_new_scan_keeps_the_outputs_and_waits_while_busy() (+6 more)

### Community 117 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.14
Nodes (17): choose_second(), connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting() (+9 more)

### Community 120 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 128 - "MicroscopeTab"
Cohesion: 0.19
Nodes (3): MicroscopeTab, SerialPort, TE2000Hub

### Community 129 - "test_flipper_page.py"
Cohesion: 0.18
Nodes (10): button(), page(), plugged(), scan(), test_a_mirror_flipped_by_hand_shows_up(), test_a_scan_that_fails(), test_lists_every_mirror_with_its_state(), test_scan_again() (+2 more)

### Community 131 - "FlipperSession"
Cohesion: 0.08
Nodes (5): MirrorPanel, FlipperPage, FlipperSession, Ui_FlipperMirrorPanel, Ui_FlipperPage

### Community 132 - "Smaller issues"
Cohesion: 0.20
Nodes (10): 14. Scan settings are not checked completely, 15. A setting removed from the app stops installed copies from starting, 16. A line scan is shown as a full 2D grid, 17. The µm scale fits only one objective, 18. A size that is not a whole number of steps gives a different scan, 19. Scrolling the mouse wheel can change a setting, 20. The microscope's values can be out of date, 21. The app and the hardware tests can still disturb each other (+2 more)

### Community 133 - "LoadingScreen"
Cohesion: 0.08
Nodes (9): Application, _end_process(), leave(), MainWindow, check_settings(), set_class_icon(), main(), main() (+1 more)

### Community 140 - "test_step_pulses.py"
Cohesion: 0.10
Nodes (15): DaqError, pulse_ticks(), step_pulses(), Stopped, daq(), FakeTask, names(), test_a_line_the_device_lacks_is_refused_before_anything_is_sent() (+7 more)

### Community 143 - ".__init__"
Cohesion: 0.18
Nodes (4): scan_signal(), _timer(), Ui_LoopbackPanel, wiring()

### Community 146 - "test_wave_preview_tab.py"
Cohesion: 0.15
Nodes (11): test_stop_and_shutdown_end_the_count(), defaults(), _names(), test_first_signal_is_drawn_in_a_square(), test_follows_the_imaging_page_once_shown(), test_one_line_scan(), test_shows_five_lines_of_the_chosen_signal(), test_warns_over_the_output_limit() (+3 more)

## Knowledge Gaps
- **3 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1089 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **54 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `gui/app.py`, `._update_scan_status`, `qtbase.py`, `pyside6_qtwidgets`, `FlipperSession`, `DevicePanel`, `PhotonPanel`, `DeviceWidgetsPanel`, `shutter_panel.py`, `microscope/base.py`, `test_signals.py`, `LoadingScreen`, `WavePreviewTab`, `imaging/page.py`, `FocusPanel`, `flipper_demo.py`, `ConnectPanel`, `device_widgets_panel.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0928030303030303 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `LoopbackPanel` to `DcPanel`, `qtbase.py`, `test_signals.py`, `test_scan_axes.py`, `.write`, `PhotonPanel`, `LoadingScreen`, `pyside6_qtwidgets`, `.__init__`, `show_error`, `SettingsPanel`, `microscope.py`, `LightSession`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `DcPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.14814814814814814 - nodes in this community are weakly interconnected._
- **Why does `Worker` connect `startup.py` to `AutoLoader`, `flipper.py`, `qtbase.py`, `FlipperSession`, `DevicePanel`, `timetagger.py`, `LoadingScreen`, `LoopbackPanel`, `.__init__`, `ScopeSession`, `flipper_demo.py`, `TaggerSession`, `microscope.py`, `LightSession`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06429070580013976 - nodes in this community are weakly interconnected._