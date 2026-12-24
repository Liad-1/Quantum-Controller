# Graph Report - Quantum-Controller  (2026-12-24)

## Corpus Check
- 149 files · ~67,301 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 39 file(s) not represented in the graph (top: .ui 24, (none) 4, .pyi 4)

## Summary
- 2164 nodes · 4319 edges · 124 communities (67 shown, 57 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 301 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `f0da3937`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_waveform_generator_page.py
- DcPanel
- PropertiesPanel
- ChannelPanel
- digital/conftest.py
- property_widget.py
- TRANSFER view ("Sent vs received")
- LoopbackPanel
- test_imaging.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- test_microscope_tab.py
- tests
- DevicePropertyTable
- ChannelPanel
- d_a_sync.py
- Instrument
- test_theme_switch.py
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- env
- microscope.py
- App
- mydaq.py
- .command
- MyDaq
- signal_tab.py
- test_inputs.py
- test_app.py
- .shutdown
- ConnectPanel
- Microscope
- settings.py
- PE4000
- ShuttersWidget
- ._try_update_from_core
- TangoStage
- LightSession
- test_coolled.py
- gui/conftest.py
- PropertyWidget
- DevicePanel
- imaging/page.py
- driver_problem
- .__init__
- TitlePage
- test_coolled_page.py
- QWidget
- test_mm_widgets.py
- Ui_WaveformGeneratorPage
- UniblitzShutter
- make_application
- steps
- updates
- ScopePanel
- test_timetagger_page.py
- show_error
- Relay
- build_ui.py
- SelectorTab
- test_scan_axes.py
- FakeCore
- app.py
- coolled/page.py
- test_signal_tab.py
- property_widget.py
- pull_request_template.md
- DeviceCheck
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- get_scan
- create_inner_property_widget
- CoolLEDPage
- compare.py
- .__init__
- PlotCanvas
- FocusPanel
- numpy
- LampPanel
- ReadOnlyLabel
- time
- SimulatedSerial
- Outputs
- ThemeSwitch
- test_mydaq_di.py
- Channel
- App
- coolled/session.py
- test_stop.py
- loopback.py
- Marzhauser/test.py
- TimeTaggerDevice
- pytest
- GridPosition
- LiveComparison
- TimeTaggerPage
- Worker
- timetagger.py
- SimulatedTagger
- FakeTango
- DeviceWidgetsPanel
- Stopped
- ShutterPanel
- FloatSpinBox
- PPropValueWidget
- StringLineEdit
- test_startup_check_reports_every_device

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 35 edges
2. `make_application()` - 32 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `PropertyWidget` - 27 edges
6. `ScopeSession` - 27 edges
7. `TangoStage` - 27 edges
8. `DevicePropertyTable` - 26 edges
9. `show_error()` - 26 edges
10. `LoopbackPanel` - 24 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `9. Much of the core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (124 total, 57 thin omitted)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (16): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+8 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "PropertiesPanel"
Cohesion: 0.20
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 6 - "digital/conftest.py"
Cohesion: 0.11
Nodes (10): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+2 more)

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.15
Nodes (15): plot_beam_path(), Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view) (+7 more)

### Community 10 - "test_imaging.py"
Cohesion: 0.17
Nodes (17): connect_simulated(), long_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+9 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.14
Nodes (4): SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "test_microscope_tab.py"
Cohesion: 0.11
Nodes (9): MicroscopeTab, TE2000Hub, tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub() (+1 more)

### Community 15 - "tests"
Cohesion: 0.05
Nodes (36): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+28 more)

### Community 20 - "d_a_sync.py"
Cohesion: 0.21
Nodes (7): _check_ao(), measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 21 - "Instrument"
Cohesion: 0.06
Nodes (11): connect(), FilterBlock, Instrument, Lamp, Nosepiece, OpticalPath, PerfectFocus, PFSOffset (+3 more)

### Community 22 - "test_theme_switch.py"
Cohesion: 0.07
Nodes (12): PlotWidget, Ui_TimeTaggerPage, plot_ao_outputs(), load_choice(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors(), test_choice_is_remembered() (+4 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.10
Nodes (10): DeviceLost, daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary() (+2 more)

### Community 25 - "set_status"
Cohesion: 0.19
Nodes (3): range_text(), set_choices(), set_status()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (21): GH_TOKEN, OPENER, OWNER, PR, SENDER, name, runs-on, steps (+13 more)

### Community 29 - "microscope.py"
Cohesion: 0.10
Nodes (13): _serial_core(), _check_config(), find_mm(), load_config(), attempt(), fail(), initialize_all(), new_core() (+5 more)

### Community 31 - "mydaq.py"
Cohesion: 0.21
Nodes (4): device_kind(), find_devices(), list_devices(), open_device()

### Community 33 - "MyDaq"
Cohesion: 0.10
Nodes (3): _check_waveform(), MyDaq, _short()

### Community 34 - "signal_tab.py"
Cohesion: 0.15
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 35 - "test_inputs.py"
Cohesion: 0.19
Nodes (6): ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 36 - "test_app.py"
Cohesion: 0.10
Nodes (12): parse_args(), _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title() (+4 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 39 - "Microscope"
Cohesion: 0.15
Nodes (4): Microscope, test_the_two_cores_take_turns(), light(), scope()

### Community 40 - "settings.py"
Cohesion: 0.09
Nodes (17): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+9 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 46 - "LightSession"
Cohesion: 0.14
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 47 - "test_coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 49 - "PropertyWidget"
Cohesion: 0.09
Nodes (5): _property_widget(), PropertyWidget, test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), test_property_widget_sets_and_follows_the_core()

### Community 51 - "imaging/page.py"
Cohesion: 0.17
Nodes (5): ImagingPage, Ui_ImagingPage, page(), small_signal(), test_without_driver_the_panels_are_greyed_out_and_it_says_why()

### Community 52 - "driver_problem"
Cohesion: 0.05
Nodes (33): _Aligner, driver_problem(), _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective (+25 more)

### Community 53 - ".__init__"
Cohesion: 0.18
Nodes (3): _timer(), Ui_LoopbackPanel, format_table()

### Community 55 - "test_coolled_page.py"
Cohesion: 0.25
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.15
Nodes (3): core(), Shutter, Turret

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "make_application"
Cohesion: 0.19
Nodes (8): make_application(), WaveformGeneratorPage, debug_page(), page(), real_page(), test_shutdown_stops_the_output(), test_without_driver_debug_mode_keeps_the_simulated_device(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.23
Nodes (9): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts(), test_missing_library_is_explained() (+1 more)

### Community 65 - "show_error"
Cohesion: 0.13
Nodes (5): show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel

### Community 67 - "build_ui.py"
Cohesion: 0.22
Nodes (8): test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console(), build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 74 - "app.py"
Cohesion: 0.12
Nodes (9): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+1 more)

### Community 76 - "test_signal_tab.py"
Cohesion: 0.18
Nodes (9): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), test_signal_parameters_must_be_finite() (+1 more)

### Community 82 - "ScopeSession"
Cohesion: 0.08
Nodes (8): _describe(), ScopeSession, job(), failed(), show_error(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 83 - "get_scan"
Cohesion: 0.12
Nodes (9): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers, main(), test_missing_driver_still_opens_the_app(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 85 - "CoolLEDPage"
Cohesion: 0.05
Nodes (16): AllPanel, LightPanel, set_quietly(), ChannelPanel, _note(), ConnectPanel, done(), failed() (+8 more)

### Community 86 - "compare.py"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotCanvas"
Cohesion: 0.11
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 90 - "numpy"
Cohesion: 0.14
Nodes (10): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise() (+2 more)

### Community 91 - "LampPanel"
Cohesion: 0.20
Nodes (4): turrets_panel(), LampPanel, Ui_LampPanel, Ui_MicroscopeTab

### Community 93 - "time"
Cohesion: 0.05
Nodes (30): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+22 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 97 - "test_mydaq_di.py"
Cohesion: 0.24
Nodes (6): _lines_where(), test_all_inputs_high(), test_all_inputs_low(), test_inputs_toggle(), test_threshold_falling(), test_threshold_rising()

### Community 98 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 99 - "App"
Cohesion: 0.18
Nodes (5): App, _role_names(), make_window(), make(), two_roles()

### Community 101 - "test_stop.py"
Cohesion: 0.08
Nodes (5): overlaps(), Overlaps, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 102 - "loopback.py"
Cohesion: 0.23
Nodes (6): analyze(), ChannelResult, clarity_word(), LoopbackResult, run_loopback(), test_loopback_results_name_the_inputs()

### Community 105 - "pytest"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 108 - "TimeTaggerPage"
Cohesion: 0.22
Nodes (4): TimeTaggerPage, page(), test_no_simulated_tagger_in_normal_mode(), test_shutdown_while_connecting_frees_the_tagger()

### Community 110 - "timetagger.py"
Cohesion: 0.20
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 111 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 114 - "Stopped"
Cohesion: 0.20
Nodes (6): DaqError, Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 863 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **57 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `signal_tab.py`, `App`, `ChannelPanel`, `pyside6_qtwidgets`, `ConnectPanel`, `app.py`, `coolled/page.py`, `PropertyWidget`, `DeviceWidgetsPanel`, `imaging/page.py`, `ConnectPanel`, `CoolLEDPage`, `ShutterPanel`, `.__init__`, `PlotCanvas`, `DevicePanel`, `imaging/page.py`, `Outputs`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `DevicePropertyTable` connect `DevicePropertyTable` to `PropertyWidget`, `PropertiesPanel`, `property_widget.py`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.1497326203208556 - nodes in this community are weakly interconnected._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11396011396011396 - nodes in this community are weakly interconnected._
- **Should `property_widget.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12 - nodes in this community are weakly interconnected._