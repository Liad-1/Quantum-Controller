# Graph Report - Quantum-Controller  (2026-12-25)

## Corpus Check
- 169 files · ~78,212 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .ui 25, (none) 4, .pyi 4)

## Summary
- 2505 nodes · 4991 edges · 133 communities (78 shown, 55 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 279 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `b3a92f8f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- numpy
- test_waveform_generator_page.py
- DcPanel
- coolled/session.py
- test_signals.py
- .__init__
- digital/conftest.py
- test_imaging.py
- LoopbackPanel
- SignalTab
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- coolled/page.py
- tests
- DevicePropertyTable
- make_application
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
- ports.py
- .command
- MyDaq
- load_config
- .__init__
- test_app.py
- DeviceSession
- ConnectPanel
- test_driver_lock.py
- test_settings.py
- PE4000
- ShuttersWidget
- FakeCore
- TangoStage
- signal_tab.py
- test_coolled.py
- microscope/session.py
- PropertyWidget
- DevicePanel
- CountsPanel
- mydaq.py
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
- Any
- test_timetagger_page.py
- SettingsPanel
- Relay
- ConnectPanel
- test_scan_axes.py
- FakeCore
- PlotWidget
- startup.py
- Ui_DevicePanel
- test_theme_switch.py
- settings.py
- pull_request_template.md
- d_a_sync.py
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- axis_channels
- TitlePage
- auto_loader.py
- GUI
- .write
- qtbase.py
- FocusPanel
- instruments.py
- .__init__
- ReadOnlyLabel
- time
- SimulatedSerial
- LampPanel
- test_auto_loader.py
- Installing the lab PC runner hook
- test_main.py
- ZStage
- icon
- test_stop.py
- coolled/page.py
- Marzhauser/test.py
- FloatSpinBox
- GridPosition
- reviews
- Worker
- AutoLoader
- loopback_panel.py
- FakeTango
- LabeledSlider
- Ui_DcPanel
- PPropValueWidget
- main.py
- PropertiesPanel
- gui/conftest.py
- LoadingScreen
- create_inner_property_widget
- StringLineEdit
- Shutter
- DeviceCheck
- microscope/base.py
- TE2000Hub
- test_style.py
- tests/conftest.py
- test_stop.py
- test_startup_check_reports_every_device
- App

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 39 edges
2. `make_application()` - 37 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `TangoStage` - 27 edges
6. `get_scan()` - 27 edges
7. `Worker` - 26 edges
8. `ScopeSession` - 26 edges
9. `show_error()` - 26 edges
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

## Communities (133 total, 55 thin omitted)

### Community 0 - "numpy"
Cohesion: 0.14
Nodes (10): slow(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range() (+2 more)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.13
Nodes (20): connect(), enabled_kinds(), finish(), ni_device(), test_a_channel_can_send_a_scan(), test_a_slow_search_keeps_the_window_responsive(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused() (+12 more)

### Community 4 - "test_signals.py"
Cohesion: 0.06
Nodes (20): ChannelPanel, Outputs, Ui_ChannelPanel, closest_option(), loop_samples(), make_signal(), make_wave(), signal_options() (+12 more)

### Community 5 - ".__init__"
Cohesion: 0.17
Nodes (3): MainWindow, parse_args(), test_debug_option()

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 8 - "test_imaging.py"
Cohesion: 0.06
Nodes (30): ImagingPage, ScanPanel, Ui_ImagingPage, Ui_ScanPanel, connect_simulated(), long_signal(), page(), small_signal() (+22 more)

### Community 10 - "SignalTab"
Cohesion: 0.10
Nodes (11): SignalTab, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_invalid_number_shows_error_on_enter() (+3 more)

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "coolled/page.py"
Cohesion: 0.13
Nodes (4): AllPanel, CoolLEDPage, Ui_CoolLEDAllPanel, Ui_CoolLEDPage

### Community 15 - "tests"
Cohesion: 0.05
Nodes (37): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+29 more)

### Community 19 - "make_application"
Cohesion: 0.15
Nodes (7): make_application(), page(), debug_page(), page(), real_page(), test_the_page_does_not_wait_for_the_driver(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 20 - ".__init__"
Cohesion: 0.10
Nodes (5): DevicesTab, SelectorTab, ThemeSwitch, Ui_MainWindow, Ui_SelectorTab

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (3): Instrument, PerfectFocus, SerialPort

### Community 22 - "config.py"
Cohesion: 0.10
Nodes (18): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, config(), lines(), scan_config(), test_both_axes_beyond_the_limit_are_reported() (+10 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (7): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "numpy"
Cohesion: 0.17
Nodes (16): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, record(), test_clarity_words(), test_constant_channel_has_an_offset_but_no_gain() (+8 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (21): GH_TOKEN, OPENER, OWNER, PR, SENDER, name, runs-on, steps (+13 more)

### Community 29 - ".open"
Cohesion: 0.16
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 31 - "ports.py"
Cohesion: 0.17
Nodes (7): _description(), _device_ids(), _PropertyKey, _reported_name(), _serialcomm(), _usb_name(), _value()

### Community 33 - "MyDaq"
Cohesion: 0.07
Nodes (8): _check_ao(), _check_waveform(), DeviceLost, MyDaq, _short(), daq(), _sweep(), test_noise()

### Community 34 - "load_config"
Cohesion: 0.11
Nodes (18): _check_config(), load_config(), attempt(), fail(), initialize_all(), _try(), FakeCore, test_comments_and_other_lines_are_ignored() (+10 more)

### Community 36 - "test_app.py"
Cohesion: 0.11
Nodes (11): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_only_the_generator_kind_connected_is_available(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+3 more)

### Community 37 - "DeviceSession"
Cohesion: 0.06
Nodes (22): DeviceSession, start_log(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages (+14 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 40 - "test_settings.py"
Cohesion: 0.06
Nodes (27): apply_settings(), read_settings(), save_setting(), SettingsError, template(), test_pressing_x_ends_the_program(), pixels(), start() (+19 more)

### Community 41 - "PE4000"
Cohesion: 0.11
Nodes (4): _check(), _level(), PE4000, test_a_reply_that_never_comes_times_out()

### Community 44 - "FakeCore"
Cohesion: 0.20
Nodes (8): Lamp, FakeCore, test_everything_at_once(), test_nothing_to_change_sends_nothing(), test_on_must_be_true_or_false(), test_one_wrong_value_sends_nothing(), test_voltages_beyond_the_limits_are_refused(), test_voltages_up_to_the_limits_are_sent()

### Community 47 - "test_coolled.py"
Cohesion: 0.10
Nodes (12): Channel, open_pe4000(), parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer() (+4 more)

### Community 48 - "microscope/session.py"
Cohesion: 0.12
Nodes (9): _describe(), job(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), unload_all() (+1 more)

### Community 49 - "PropertyWidget"
Cohesion: 0.12
Nodes (3): _property_widget(), turrets_panel(), PropertyWidget

### Community 50 - "DevicePanel"
Cohesion: 0.08
Nodes (4): DevicePanel, connect(), WaveformGeneratorPage, Ui_WaveformGeneratorPage

### Community 52 - "mydaq.py"
Cohesion: 0.08
Nodes (11): device_kind(), driver_problem(), find_devices(), list_devices(), open_device(), driver(), test_driver_broken(), test_driver_not_installed() (+3 more)

### Community 53 - "ScopePanel"
Cohesion: 0.17
Nodes (3): ScopePanel, ShutterPanel, Ui_ShutterPanel

### Community 54 - "test_inputs.py"
Cohesion: 0.14
Nodes (8): run_loopback(), ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 55 - "test_coolled_page.py"
Cohesion: 0.25
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 57 - "test_alignment.py"
Cohesion: 0.13
Nodes (16): _Aligner, _find_start(), _valid_correlation(), feed(), record(), rng(), sent(), test_constant_signal_is_noted_as_approximate() (+8 more)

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

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (25): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, choose_second(), connect() (+17 more)

### Community 67 - "ConnectPanel"
Cohesion: 0.24
Nodes (3): ConnectPanel, done(), failed()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.19
Nodes (8): from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_labels_name_the_channel(), test_values_go_to_the_channels_of_their_axes()

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 72 - "PlotWidget"
Cohesion: 0.15
Nodes (3): PlotWidget, TimeTaggerPage, Ui_TimeTaggerPage

### Community 74 - "startup.py"
Cohesion: 0.11
Nodes (11): show_error(), check_settings(), apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors() (+3 more)

### Community 76 - "test_theme_switch.py"
Cohesion: 0.19
Nodes (7): plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_choice_of_an_earlier_version_moves_to_the_settings(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 77 - "settings.py"
Cohesion: 0.18
Nodes (8): apply_saved_scan(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range()

### Community 79 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 82 - "ScopeSession"
Cohesion: 0.11
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 85 - "auto_loader.py"
Cohesion: 0.13
Nodes (7): identify(), Supported, list_ports(), Port, test_identify(), test_list_leaves_out_hubs_parts_and_the_usb_side_of_com_ports(), test_this_pc_can_be_listed()

### Community 88 - "qtbase.py"
Cohesion: 0.14
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 90 - "instruments.py"
Cohesion: 0.15
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 93 - "time"
Cohesion: 0.05
Nodes (30): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+22 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.25
Nodes (3): SimulatedSerial, test_a_slow_reply_is_waited_for(), slow_reply()

### Community 96 - "test_auto_loader.py"
Cohesion: 0.19
Nodes (11): ports(), Rig, test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(), test_every_device_is_tried_when_the_ports_cannot_be_listed(), test_known_devices_are_loaded_and_others_skipped(), test_nothing_more_is_connected_once_the_app_closes(), test_the_app_can_be_opened_while_a_device_is_still_loading(), test_the_app_does_not_open_by_itself_when_one_is_missing() (+3 more)

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "test_main.py"
Cohesion: 0.15
Nodes (7): FakeApp, FakeLoader, test_closing_the_window_shuts_the_app_down(), test_missing_driver_still_opens_the_app(), __init__(), test_the_app_takes_the_place_of_the_loading_panel(), window()

### Community 100 - "icon"
Cohesion: 0.33
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 101 - "test_stop.py"
Cohesion: 0.11
Nodes (5): _serial_core(), overlaps(), Overlaps, test_the_two_cores_take_turns(), light()

### Community 102 - "coolled/page.py"
Cohesion: 0.08
Nodes (9): LightPanel, set_quietly(), ChannelPanel, _note(), OutputsPanel, UnitPanel, Ui_CoolLEDChannelPanel, Ui_CoolLEDOutputsPanel (+1 more)

### Community 105 - "GridPosition"
Cohesion: 0.05
Nodes (23): channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+15 more)

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 111 - "loopback_panel.py"
Cohesion: 0.13
Nodes (3): DaqError, Stopped, wiring()

### Community 116 - "main.py"
Cohesion: 0.20
Nodes (5): Application, _end_process(), leave(), main(), test_a_stuck_driver_does_not_keep_the_program_running()

### Community 117 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 118 - "gui/conftest.py"
Cohesion: 0.12
Nodes (4): driver_problem(), errors(), scan_file(), theme_file()

### Community 123 - "Shutter"
Cohesion: 0.11
Nodes (4): core(), Shutter, test_property_widget_refuses_a_missing_property(), Turret

### Community 128 - "microscope/base.py"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 129 - "TE2000Hub"
Cohesion: 0.20
Nodes (8): TE2000Hub, 1. Package overview, 2.1 Start-up and main window, 2.2 Waveform Generator, Imaging and signals, 2.3 Time Tagger, microscope and light source, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

### Community 131 - "test_style.py"
Cohesion: 0.21
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 135 - "tests/conftest.py"
Cohesion: 0.23
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 140 - "test_stop.py"
Cohesion: 0.18
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 148 - "App"
Cohesion: 0.13
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

## Knowledge Gaps
- **4 isolated node(s):** `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 993 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **55 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `microscope/base.py` to `test_signals.py`, `test_imaging.py`, `SignalTab`, `App`, `.__init__`, `config.py`, `ConnectPanel`, `ConnectPanel`, `signal_tab.py`, `PropertyWidget`, `DevicePanel`, `mydaq.py`, `ScopePanel`, `DeviceWidgetsPanel`, `ConnectPanel`, `pyside6_qtwidgets`, `Ui_DevicePanel`, `qtbase.py`, `loopback_panel.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **What connects `Ideal y = x Reference Line`, `Plan: Sent vs Received View`, `GRAPH_REPORT.md / wiki index` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `numpy` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `Worker` connect `Worker` to `test_main.py`, `coolled/session.py`, `pyside6_qtwidgets`, `LoopbackPanel`, `loopback_panel.py`, `microscope/session.py`, `ScopeSession`, `DevicePanel`, `mydaq.py`, `auto_loader.py`, `main.py`, `qtbase.py`, `TaggerSession`, `.open`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12962962962962962 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `.command` to `Marzhauser/test.py`, `startup.py`, `TangoStage`, `time`, `App`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `test_signals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05608322026232474 - nodes in this community are weakly interconnected._