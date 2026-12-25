# Graph Report - parallel-work  (2026-12-25)

## Corpus Check
- 167 files · ~76,240 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .ui 24, (none) 5, .pyi 4)

## Summary
- 2459 nodes · 4867 edges · 143 communities (89 shown, 54 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 274 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `7ab0508d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .read_ai
- test_waveform_generator_page.py
- DcPanel
- coolled/session.py
- test_signals.py
- startup.py
- digital/conftest.py
- device_property_table.py
- test_raster.py
- LoopbackPanel
- load_config
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- .__init__
- tests
- DevicePropertyTable
- SignalTab
- TitlePage
- Instrument
- test_imaging.py
- ConnectPanel
- analog/conftest.py
- gui/app.py
- TaggerSession
- build
- env
- .open
- App
- FakeCore
- .command
- ._back_to_dc
- d_a_sync.py
- pytest
- test_app.py
- DeviceSession
- ConnectPanel
- Microscope
- test_settings.py
- PE4000
- ShuttersWidget
- Smaller issues
- TangoStage
- .set_dc
- test_coolled.py
- microscope/session.py
- make_application
- DevicePanel
- loopback_panel.py
- driver_problem
- microscope/session.py
- test_microscope_tab.py
- test_coolled_page.py
- QWidget
- test_alignment.py
- DeviceWidgetsPanel
- UniblitzShutter
- App
- steps
- updates
- set_quietly
- test_timetagger_page.py
- show_error
- Relay
- ConnectPanel
- test_scan_axes.py
- FakeCore
- theme.py
- Ui_DevicePanel
- test_main.py
- settings.py
- pull_request_template.md
- compare.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- SettingsPanel
- .__init__
- auto_loader.py
- GUI
- test_first_window.py
- qtbase.py
- FocusPanel
- instruments.py
- tab.py
- ReadOnlyLabel
- time
- SimulatedSerial
- outputs_panel.py
- test_auto_loader.py
- Installing the lab PC runner hook
- .__init__
- Robustness
- ScopePanel
- test_stop.py
- coolled/page.py
- Marzhauser/test.py
- .__init__
- MyDaq
- reviews
- Worker
- AutoLoader
- TRANSFER view ("Sent vs received")
- FakeTango
- property_widget.py
- LampPanel
- main.py
- find_devices
- PropertiesPanel
- PlotWidget
- LoadingScreen
- create_inner_property_widget
- auto_loader.py
- test_startup_check_reports_every_device
- Shutter
- DeviceCheck
- microscope/base.py
- TE2000Hub
- GridPosition
- LiveComparison
- build_ui.py
- gui/conftest.py
- ._try_update_from_core
- tests/conftest.py
- .auto_connect
- timetagger.py
- test_theme_switch.py
- test_stop.py
- mydaq.py
- test_inputs.py
- theme_switch.py

## God Nodes (most connected - your core abstractions)
1. `make_application()` - 36 edges
2. `set_status()` - 35 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `Worker` - 27 edges
6. `TangoStage` - 27 edges
7. `ScopeSession` - 26 edges
8. `show_error()` - 26 edges
9. `PropertyWidget` - 24 edges
10. `PE4000` - 24 edges

## Surprising Connections (you probably didn't know these)
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/mydaq.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py

## Import Cycles
- 2-file cycle: `app/config.py -> app/settings.py -> app/config.py`

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (143 total, 54 thin omitted)

### Community 0 - ".read_ai"
Cohesion: 0.22
Nodes (4): slow(), _analyze_sine(), test_noise(), test_sine_waveform()

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.13
Nodes (20): connect(), enabled_kinds(), finish(), ni_device(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused() (+12 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signals.py"
Cohesion: 0.06
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "device_property_table.py"
Cohesion: 0.10
Nodes (4): device_icon(), icon(), test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property()

### Community 8 - "test_raster.py"
Cohesion: 0.12
Nodes (17): check_scan_fits(), generate_raster_waveform(), ScanConfigError, config(), lines(), scan_config(), test_both_axes_beyond_the_limit_are_reported(), test_coordinates_are_the_pixels_in_um() (+9 more)

### Community 10 - "load_config"
Cohesion: 0.12
Nodes (17): load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored(), test_device_that_cannot_be_unloaded_does_not_stop_the_rest() (+9 more)

### Community 11 - "SimulatedDaq"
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

### Community 19 - "SignalTab"
Cohesion: 0.11
Nodes (11): SignalTab, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_invalid_number_shows_error_on_enter() (+3 more)

### Community 22 - "test_imaging.py"
Cohesion: 0.17
Nodes (17): connect_simulated(), long_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+9 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 25 - "gui/app.py"
Cohesion: 0.11
Nodes (4): DevicesTab, SelectorTab, Ui_MainWindow, Ui_SelectorTab

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (21): GH_TOKEN, OPENER, OWNER, PR, SENDER, name, runs-on, steps (+13 more)

### Community 29 - ".open"
Cohesion: 0.14
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 31 - "FakeCore"
Cohesion: 0.20
Nodes (8): Lamp, FakeCore, test_everything_at_once(), test_nothing_to_change_sends_nothing(), test_on_must_be_true_or_false(), test_one_wrong_value_sends_nothing(), test_voltages_beyond_the_limits_are_refused(), test_voltages_up_to_the_limits_are_sent()

### Community 34 - "d_a_sync.py"
Cohesion: 0.13
Nodes (12): _valid_correlation(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), measure_offset(), next_chunk() (+4 more)

### Community 35 - "pytest"
Cohesion: 0.19
Nodes (14): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+6 more)

### Community 36 - "test_app.py"
Cohesion: 0.11
Nodes (11): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_only_the_generator_kind_connected_is_available(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+3 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.27
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 39 - "Microscope"
Cohesion: 0.17
Nodes (3): Microscope, test_the_two_cores_take_turns(), scope()

### Community 40 - "test_settings.py"
Cohesion: 0.15
Nodes (12): apply_settings(), read_settings(), save_setting(), SettingsError, template(), defaults(), test_bad_settings_are_reported_and_not_used(), test_first_start_writes_a_file_that_changes_nothing() (+4 more)

### Community 41 - "PE4000"
Cohesion: 0.11
Nodes (3): _check(), _level(), PE4000

### Community 44 - "Smaller issues"
Cohesion: 0.12
Nodes (16): SerialPort, 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other (+8 more)

### Community 47 - "test_coolled.py"
Cohesion: 0.09
Nodes (14): Channel, open_pe4000(), parse_css(), _serial_core(), test_analogue_outputs_and_pod_are_remembered(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device() (+6 more)

### Community 48 - "microscope/session.py"
Cohesion: 0.14
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 49 - "make_application"
Cohesion: 0.13
Nodes (10): make_application(), page(), small_signal(), test_without_driver_debug_mode_can_still_connect_the_simulated_device(), test_without_driver_the_panels_are_greyed_out_and_it_says_why(), debug_page(), page(), real_page() (+2 more)

### Community 51 - "loopback_panel.py"
Cohesion: 0.13
Nodes (5): _timer(), Ui_LoopbackPanel, DaqError, Stopped, wiring()

### Community 52 - "driver_problem"
Cohesion: 0.21
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 53 - "microscope/session.py"
Cohesion: 0.13
Nodes (5): _describe(), job(), failed(), show_error(), unload_all()

### Community 54 - "test_microscope_tab.py"
Cohesion: 0.14
Nodes (6): tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub()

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

### Community 60 - "App"
Cohesion: 0.13
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "set_quietly"
Cohesion: 0.23
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (19): _bins(), _check_trigger(), SimulatedTagger, TimeTaggerDevice, connect(), page(), test_auto_connect_opens_a_found_tagger_only(), fake_open() (+11 more)

### Community 65 - "show_error"
Cohesion: 0.21
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 67 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.10
Nodes (7): Focus, PFSOffset, ZStage, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 74 - "theme.py"
Cohesion: 0.14
Nodes (10): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+2 more)

### Community 76 - "test_main.py"
Cohesion: 0.15
Nodes (7): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel(), window()

### Community 77 - "settings.py"
Cohesion: 0.22
Nodes (7): _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range()

### Community 79 - "compare.py"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 82 - "ScopeSession"
Cohesion: 0.11
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 85 - "auto_loader.py"
Cohesion: 0.17
Nodes (7): _description(), _device_ids(), _PropertyKey, _reported_name(), _serialcomm(), _usb_name(), _value()

### Community 87 - "test_first_window.py"
Cohesion: 0.21
Nodes (4): pixels(), start(), starts(), test_the_taskbar_icon_is_the_logo()

### Community 88 - "qtbase.py"
Cohesion: 0.09
Nodes (7): follow_theme(), PlotCanvas, print_colors(), swap_colors(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 90 - "instruments.py"
Cohesion: 0.15
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 91 - "tab.py"
Cohesion: 0.16
Nodes (4): _property_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 93 - "time"
Cohesion: 0.06
Nodes (30): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+22 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.21
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 96 - "test_auto_loader.py"
Cohesion: 0.19
Nodes (11): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+3 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - ".__init__"
Cohesion: 0.17
Nodes (3): MainWindow, parse_args(), test_debug_option()

### Community 99 - "Robustness"
Cohesion: 0.22
Nodes (6): start_log(), 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 7. A lost Time Tagger still shows as connected, 8. Most of the program logs nothing, Robustness

### Community 100 - "ScopePanel"
Cohesion: 0.17
Nodes (3): ScopePanel, ShutterPanel, Ui_ShutterPanel

### Community 102 - "coolled/page.py"
Cohesion: 0.13
Nodes (5): AllPanel, LightPanel, UnitPanel, Ui_CoolLEDAllPanel, Ui_CoolLEDUnitPanel

### Community 105 - "MyDaq"
Cohesion: 0.20
Nodes (3): MyDaq, _short(), Loopback

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 111 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 113 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 115 - "main.py"
Cohesion: 0.20
Nodes (5): Application, _end_process(), leave(), main(), test_a_stuck_driver_does_not_keep_the_program_running()

### Community 116 - "find_devices"
Cohesion: 0.29
Nodes (4): device_kind(), find_devices(), list_devices(), test_package_missing()

### Community 117 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "PlotWidget"
Cohesion: 0.14
Nodes (3): PlotWidget, TimeTaggerPage, Ui_TimeTaggerPage

### Community 120 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 121 - "auto_loader.py"
Cohesion: 0.13
Nodes (7): identify(), Supported, list_ports(), Port, test_identify(), test_list_leaves_out_hubs_parts_and_the_usb_side_of_com_ports(), test_this_pc_can_be_listed()

### Community 123 - "Shutter"
Cohesion: 0.15
Nodes (3): core(), Shutter, Turret

### Community 128 - "microscope/base.py"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 129 - "TE2000Hub"
Cohesion: 0.20
Nodes (8): TE2000Hub, 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

### Community 132 - "build_ui.py"
Cohesion: 0.16
Nodes (9): test_pressing_x_ends_the_program(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console(), build(), compile_ui(), find_uic(), main(), stale_files() (+1 more)

### Community 133 - "gui/conftest.py"
Cohesion: 0.15
Nodes (3): driver_problem(), errors(), theme_file()

### Community 135 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 137 - "timetagger.py"
Cohesion: 0.24
Nodes (3): _library(), list_taggers(), open_tagger()

### Community 139 - "test_theme_switch.py"
Cohesion: 0.20
Nodes (6): plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 140 - "test_stop.py"
Cohesion: 0.18
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 142 - "mydaq.py"
Cohesion: 0.14
Nodes (3): open_device(), get_scan(), Micro-Manager drivers

### Community 147 - "test_inputs.py"
Cohesion: 0.13
Nodes (9): run_loopback(), ai_channels(), test_configured_scan_loopback(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting() (+1 more)

## Knowledge Gaps
- **4 isolated node(s):** `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 979 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **54 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `microscope/base.py` to `ConnectPanel`, `pyside6_qtwidgets`, `ScopePanel`, `test_signals.py`, `ConnectPanel`, `.__init__`, `timetagger.py`, `.__init__`, `test_coolled.py`, `mydaq.py`, `DevicePanel`, `SignalTab`, `ConnectPanel`, `qtbase.py`, `gui/app.py`, `DeviceWidgetsPanel`, `tab.py`, `App`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **What connects `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12962962962962962 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `Relay`, `Worker`, `microscope/session.py`, `test_microscope_tab.py`, `tab.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05913461538461538 - nodes in this community are weakly interconnected._
- **Why does `App` connect `App` to `.command`, `Marzhauser/test.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08232118758434548 - nodes in this community are weakly interconnected._