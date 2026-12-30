# Graph Report - Quantum-Controller  (2026-12-30)

## Corpus Check
- 171 files · ~86,677 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 41 file(s) not represented in the graph (top: .ui 26, (none) 4, .pyi 4)

## Summary
- 2672 nodes · 5476 edges · 148 communities (87 shown, 61 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `3d5c63c6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- set_status
- WaveformGeneratorPage
- DcPanel
- auto_loader.py
- test_signals.py
- startup.py
- ShuttersWidget
- PhotonPanel
- test_imaging.py
- LoopbackPanel
- test_signal_tab.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- TRANSFER view ("Sent vs received")
- tests
- DevicePropertyTable
- property_widget.py
- TimeTaggerDevice
- ZStage
- get_scan
- ConnectPanel
- analog/conftest.py
- numpy
- TaggerSession
- build
- env
- LightSession
- App
- test_mm_widgets.py
- .__init__
- SimulatedTagger
- load_config
- .__init__
- test_app.py
- config.py
- DevicePanel
- Instrument
- settings.py
- PE4000
- test_stop.py
- FakeCore
- TangoStage
- LightPanel
- coolled.py
- test_waveform_generator_page.py
- ImagingPage
- ScanPanel
- CountsPanel
- DeviceSession
- PropertyWidget
- test_inputs.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- test_pixel_indices.py
- UniblitzShutter
- Microscope
- steps
- updates
- LiveComparison
- MioDaq
- .__init__
- SettingsPanel
- Microscope
- test_scan_axes.py
- 2. Software workflow
- PropertiesPanel
- theme.py
- test_startup_needs_the_hub
- TimeTaggerPage
- ZStage
- pull_request_template.md
- settings.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- test_microscope_tab.py
- test_first_window.py
- test_theme_switch.py
- GUI
- plot_comparison
- PlotWidget
- tests/conftest.py
- set_quietly
- microscope.py
- ReadOnlyLabel
- time
- create_inner_property_widget
- GridPosition
- test_auto_loader.py
- Installing the lab PC runner hook
- ConnectPanel
- timetagger.py
- DeviceWidgetsPanel
- test_stop.py
- ConnectPanel
- FakeTask
- device_check.py
- Ui_DcPanel
- reviews
- Worker
- test_driver_problem.py
- AutoLoader
- gui/conftest.py
- test_style.py
- property_widget.py
- Marzhauser/test.py
- build_ui.py
- make_application
- MMPort
- test_timetagger_page.py
- .write
- Ui_DevicePanel
- live_counts.py
- coolled.py
- FakeTango
- DeviceCheck
- miodaq/__init__.py
- tab.py
- .open
- pathlib
- finish
- Smaller issues
- LoadingScreen
- .__init__
- FakeLoader
- ._update_scan_status
- test_step_pulses.py
- 2. Software workflow
- test_the_page_does_not_wait_for_the_driver
- Robustness
- config

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 46 edges
2. `make_application()` - 40 edges
3. `MioDaq` - 36 edges
4. `get_scan()` - 32 edges
5. `show_error()` - 30 edges
6. `PE4000` - 29 edges
7. `AutoLoader` - 27 edges
8. `TangoStage` - 27 edges
9. `ScopeSession` - 26 edges
10. `load_config()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `3. A former pulse channel keeps its high trigger level` --references--> `set_pulse_trigger()`  [INFERRED]
  PROBLEMS.md → app/gui/timetagger/session.py
- `9. Two open copies of the app disturb each other` --references--> `MioDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/miodaq.py
- `14. Scan settings are not checked completely` --references--> `check_settings()`  [INFERRED]
  PROBLEMS.md → app/gui/startup.py
- `15. A setting removed from the app stops installed copies from starting` --references--> `read_settings()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `18. A size that is not a whole number of steps gives a different scan` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (148 total, 61 thin omitted)

### Community 0 - "set_status"
Cohesion: 0.09
Nodes (8): range_text(), ScopePanel, set_choices(), FocusPanel, LampPanel, set_status(), Ui_FocusPanel, Ui_LampPanel

### Community 1 - "WaveformGeneratorPage"
Cohesion: 0.16
Nodes (6): WaveformGeneratorPage, debug_page(), page(), real_page(), test_without_driver_debug_mode_keeps_the_simulated_device(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 3 - "auto_loader.py"
Cohesion: 0.11
Nodes (14): identify(), _description(), _device_ids(), list_ports(), Port, _PropertyKey, _reported_name(), _serialcomm() (+6 more)

### Community 4 - "test_signals.py"
Cohesion: 0.05
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 5 - "startup.py"
Cohesion: 0.07
Nodes (14): Application, _end_process(), leave(), MainWindow, check_settings(), parse_args(), set_class_icon(), main() (+6 more)

### Community 8 - "test_imaging.py"
Cohesion: 0.09
Nodes (31): connect_simulated(), long_signal(), photon_page(), run_to_end(), test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers() (+23 more)

### Community 10 - "test_signal_tab.py"
Cohesion: 0.09
Nodes (14): SignalTab, Ui_SignalTab, scan_rate(), _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape() (+6 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.17
Nodes (3): SimulatedDaq, test_the_limit_itself_is_allowed(), test_a_line_the_device_lacks_is_refused_before_anything_is_sent()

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

### Community 19 - "property_widget.py"
Cohesion: 0.10
Nodes (4): device_icon(), icon(), test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property()

### Community 20 - "TimeTaggerDevice"
Cohesion: 0.16
Nodes (3): TimeTaggerDevice, test_pixels_are_counted_from_each_pulse_on(), test_real_driver_calls()

### Community 21 - "ZStage"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 22 - "get_scan"
Cohesion: 0.14
Nodes (18): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, 16. A line scan is shown as a full 2D grid, lines(), scan_config(), test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check() (+10 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.11
Nodes (9): daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results() (+1 more)

### Community 25 - "numpy"
Cohesion: 0.16
Nodes (16): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+8 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (22): GH_TOKEN, OPENER, OWNER, PR, PROTECTED, SENDER, name, runs-on (+14 more)

### Community 29 - "LightSession"
Cohesion: 0.08
Nodes (5): LightSession, failed(), failed(), show_error(), Relay

### Community 31 - "test_mm_widgets.py"
Cohesion: 0.15
Nodes (3): core(), Shutter, Turret

### Community 33 - "SimulatedTagger"
Cohesion: 0.13
Nodes (4): _bins(), SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 34 - "load_config"
Cohesion: 0.12
Nodes (19): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+11 more)

### Community 36 - "test_app.py"
Cohesion: 0.09
Nodes (13): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+5 more)

### Community 37 - "config.py"
Cohesion: 0.08
Nodes (6): Supported, show_error(), show_error(), wiring(), plot_beam_path(), Micro-Manager drivers

### Community 39 - "Instrument"
Cohesion: 0.07
Nodes (8): FilterBlock, Instrument, Nosepiece, OpticalPath, PerfectFocus, SerialPort, StateDevice, TE2000Hub

### Community 40 - "settings.py"
Cohesion: 0.13
Nodes (16): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_new_scan_is_used_everywhere_and_saved(), test_photon_channels_are_listed_and_saved(), test_bad_settings_are_reported_and_not_used() (+8 more)

### Community 41 - "PE4000"
Cohesion: 0.11
Nodes (3): _check(), _level(), PE4000

### Community 42 - "test_stop.py"
Cohesion: 0.17
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 44 - "FakeCore"
Cohesion: 0.20
Nodes (8): Lamp, FakeCore, test_everything_at_once(), test_nothing_to_change_sends_nothing(), test_on_must_be_true_or_false(), test_one_wrong_value_sends_nothing(), test_voltages_beyond_the_limits_are_refused(), test_voltages_up_to_the_limits_are_sent()

### Community 45 - "TangoStage"
Cohesion: 0.12
Nodes (3): main(), TangoError, TangoStage

### Community 46 - "LightPanel"
Cohesion: 0.09
Nodes (7): AllPanel, LightPanel, OutputsPanel, UnitPanel, Ui_CoolLEDAllPanel, Ui_CoolLEDOutputsPanel, Ui_CoolLEDUnitPanel

### Community 47 - "coolled.py"
Cohesion: 0.08
Nodes (16): Channel, open_pe4000(), parse_css(), SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply(), test_analogue_outputs_and_pod_are_remembered() (+8 more)

### Community 48 - "test_waveform_generator_page.py"
Cohesion: 0.18
Nodes (12): connect(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine(), test_debug_mode_plays_the_configured_signal(), test_digital_line_is_set_at_once() (+4 more)

### Community 54 - "test_inputs.py"
Cohesion: 0.08
Nodes (18): run_loopback(), ai_channels(), slow(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy() (+10 more)

### Community 55 - "test_coolled_page.py"
Cohesion: 0.21
Nodes (13): connect(), page(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected() (+5 more)

### Community 56 - "QWidget"
Cohesion: 0.13
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

### Community 58 - "test_pixel_indices.py"
Cohesion: 0.27
Nodes (7): find_steps(), pixel_indices(), test_an_axis_of_one_pixel(), test_every_pixel_of_the_default_scan_once(), test_line_scan_stays_on_one_row(), test_order_of_the_pixels(), visit_order()

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "Microscope"
Cohesion: 0.10
Nodes (7): _serial_core(), test_the_two_cores_take_turns(), light(), scope(), lab(), test_no_microscope(), test_the_answer()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "MioDaq"
Cohesion: 0.07
Nodes (9): _check_ao(), _check_line(), _check_waveform(), DeviceLost, MioDaq, _short(), 2.4 Measurement branches, _sweep() (+1 more)

### Community 65 - ".__init__"
Cohesion: 0.09
Nodes (5): SelectorTab, ThemeSwitch, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 67 - "Microscope"
Cohesion: 0.14
Nodes (4): Microscope, FakeCore, test_a_failure_in_one_does_not_skip_the_other(), test_closes_the_shutter_and_turns_the_lamp_off()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (9): from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel(), test_labels_name_the_channel() (+1 more)

### Community 71 - "2. Software workflow"
Cohesion: 0.33
Nodes (5): 2.1 Whole run, 2.3 General loop, 2.5 Exit, 2.6 Threads over time, 2. Software workflow

### Community 72 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 74 - "theme.py"
Cohesion: 0.16
Nodes (8): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), system_is_light(), use()

### Community 75 - "test_startup_needs_the_hub"
Cohesion: 0.22
Nodes (4): test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_button_shows_the_state_and_switches_it(), test_startup_needs_the_hub()

### Community 79 - "settings.py"
Cohesion: 0.14
Nodes (8): apply_saved_scan(), _exposure(), _input_pair(), _number(), _pair(), _positive_pair(), _range(), _trigger()

### Community 82 - "ScopeSession"
Cohesion: 0.16
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 83 - "test_microscope_tab.py"
Cohesion: 0.15
Nodes (8): FakeScope, loaded_core(), tab(), test_closing_makes_the_microscope_safe_before_unloading(), test_closing_unloads_even_if_making_safe_fails(), test_closing_while_connecting_makes_it_safe_too(), test_connect_failure_is_reported(), test_disconnecting_leaves_the_shutter_and_lamp_alone()

### Community 84 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 85 - "test_theme_switch.py"
Cohesion: 0.15
Nodes (9): plot_ao_outputs(), load_choice(), save_choice(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system() (+1 more)

### Community 87 - "plot_comparison"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotWidget"
Cohesion: 0.13
Nodes (5): follow_theme(), PlotCanvas, PlotWidget, print_colors(), swap_colors()

### Community 89 - "tests/conftest.py"
Cohesion: 0.18
Nodes (6): _hardware_folder(), no_real_ports_are_asked(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 90 - "set_quietly"
Cohesion: 0.23
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 91 - "microscope.py"
Cohesion: 0.10
Nodes (14): ask_microscope(), can_ask(), _check_config(), connect(), find_microscope(), find_mm(), new_core(), open_microscope() (+6 more)

### Community 93 - "time"
Cohesion: 0.07
Nodes (26): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+18 more)

### Community 94 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 96 - "test_auto_loader.py"
Cohesion: 0.18
Nodes (13): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+5 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 99 - "timetagger.py"
Cohesion: 0.20
Nodes (6): _open(), set_pulse_trigger(), _check_trigger(), _library(), list_taggers(), open_tagger()

### Community 100 - "DeviceWidgetsPanel"
Cohesion: 0.21
Nodes (3): DeviceWidgetsPanel, factory(), Ui_DeviceWidgetsPanel

### Community 102 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 109 - "test_driver_problem.py"
Cohesion: 0.16
Nodes (9): driver_problem(), find_devices(), _is_miodaq(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing() (+1 more)

### Community 110 - "AutoLoader"
Cohesion: 0.15
Nodes (4): AutoLoader, done(), failed(), ask()

### Community 111 - "gui/conftest.py"
Cohesion: 0.18
Nodes (4): driver_problem(), errors(), scan_file(), theme_file()

### Community 112 - "test_style.py"
Cohesion: 0.21
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 113 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 115 - "build_ui.py"
Cohesion: 0.32
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 116 - "make_application"
Cohesion: 0.17
Nodes (10): App, make_application(), make_window(), make(), two_roles(), page(), small_signal(), test_serpentine_is_used_everywhere_and_saved() (+2 more)

### Community 118 - "test_timetagger_page.py"
Cohesion: 0.13
Nodes (18): choose_second(), connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting() (+10 more)

### Community 128 - "tab.py"
Cohesion: 0.09
Nodes (6): _property_widget(), turrets_panel(), ShutterPanel, MicroscopeTab, Ui_MicroscopeTab, Ui_ShutterPanel

### Community 131 - "finish"
Cohesion: 0.38
Nodes (5): finish(), ni_device(), test_failed_device_does_not_fall_back_in_normal_mode(), test_no_simulated_device_in_normal_mode(), test_only_miodaqs_are_listed()

### Community 132 - "Smaller issues"
Cohesion: 0.11
Nodes (18): 12. Only the mioDAQ is tested on real hardware, 13. CI does not check the versions of the lab PC's packages, 14. Scan settings are not checked completely, 15. A setting removed from the app stops installed copies from starting, 17. The µm scale fits only one objective, 18. A size that is not a whole number of steps gives a different scan, 19. Scrolling the mouse wheel can change a setting, 1. Focus has no limit set in the app (+10 more)

### Community 140 - "test_step_pulses.py"
Cohesion: 0.16
Nodes (12): DaqError, pulse_ticks(), step_pulses(), Stopped, names(), test_a_pulse_where_an_output_changes(), test_one_pulse_per_pixel_of_other_scans(), test_one_pulse_per_pixel_of_the_scan() (+4 more)

### Community 141 - "2. Software workflow"
Cohesion: 0.20
Nodes (8): 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, Quantum Controller — architecture, 1. Build, test and release, Quantum Controller — workflows

### Community 143 - "Robustness"
Cohesion: 0.22
Nodes (8): start_log(), 10. Lost photon counts are not reported, 11. Most of the program logs nothing, 4. Hardware calls can freeze the window, 5. Disconnecting hides a failure to set the outputs to 0 V, 8. Using an instrument while the app is still loading can stop the loading, 9. Two open copies of the app disturb each other, Robustness

### Community 146 - "config"
Cohesion: 0.25
Nodes (4): test_pixels_appear_as_the_point_reaches_them(), test_stop_and_shutdown_end_the_count(), defaults(), config()

## Knowledge Gaps
- **3 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1044 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **61 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `tab.py`, `ConnectPanel`, `pyside6_qtwidgets`, `config.py`, `DeviceWidgetsPanel`, `PhotonPanel`, `device_check.py`, `DevicePanel`, `._update_scan_status`, `test_signals.py`, `.__init__`, `test_signal_tab.py`, `ConnectPanel`, `ImagingPage`, `ScanPanel`, `ConnectPanel`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `set_status` be split into smaller, more focused modules?**
  _Cohesion score 0.09191919191919191 - nodes in this community are weakly interconnected._
- **Why does `PropertyWidget` connect `PropertyWidget` to `tab.py`, `property_widget.py`, `DevicePropertyTable`, `property_widget.py`, `QWidget`, `create_inner_property_widget`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `auto_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11264367816091954 - nodes in this community are weakly interconnected._
- **Why does `TangoStage` connect `TangoStage` to `Marzhauser/test.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05456095481670929 - nodes in this community are weakly interconnected._