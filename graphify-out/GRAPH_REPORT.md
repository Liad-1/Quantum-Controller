# Graph Report - Quantum-Controller  (2026-12-23)

## Corpus Check
- 147 files · ~63,399 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 38 file(s) not represented in the graph (top: .ui 24, .pyi 4, (none) 3)

## Summary
- 2031 nodes · 4046 edges · 104 communities (66 shown, 38 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 287 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `230f0848`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_waveform_generator_page.py
- DcPanel
- FocusPanel
- ChannelPanel
- digital/conftest.py
- property_widget.py
- compare.py
- LoopbackPanel
- pytest
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- ZStage
- tests
- DevicePropertyTable
- make_application
- d_a_sync.py
- Instrument
- test_theme_switch.py
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- instruments.py
- Worker
- .write
- _check_waveform
- signal_tab.py
- PlotWidget
- test_app.py
- ScopePanel
- ConnectPanel
- Microscope
- settings.py
- PE4000
- ShuttersWidget
- README.md
- shutter_panel.py
- LightSession
- test_coolled.py
- .__init__
- PropertyWidget
- DevicePanel
- imaging/page.py
- test_requirements.py
- .__init__
- PropertiesPanel
- test_coolled_page.py
- QWidget
- test_mm_widgets.py
- WaveformGeneratorPage
- UniblitzShutter
- make_application
- steps
- updates
- test_style.py
- test_timetagger_page.py
- show_error
- Relay
- load_config
- test_mydaq_analog.py
- test_scan_axes.py
- test_inputs.py
- app.py
- tab.py
- _Aligner
- property_widget.py
- pull_request_template.md
- .__init__
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- get_scan
- create_inner_property_widget
- LightPanel
- set_quietly
- CoolLEDPage
- PlotCanvas
- test_microscope_tab.py
- loopback.py
- mydaq.py
- ReadOnlyLabel
- time
- SimulatedSerial
- main.py
- tab.py
- Channel
- OutputsPanel
- coolled/session.py
- unit_panel.py
- .__init__

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 33 edges
2. `MyDaq` - 32 edges
3. `PE4000` - 29 edges
4. `make_application()` - 29 edges
5. `ScopeSession` - 26 edges
6. `show_error()` - 26 edges
7. `PropertyWidget` - 25 edges
8. `DevicePropertyTable` - 24 edges
9. `SimulatedDaq` - 23 edges
10. `PE4000` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (104 total, 38 thin omitted)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (17): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "ChannelPanel"
Cohesion: 0.07
Nodes (13): ChannelPanel, SignalTab, Ui_ChannelPanel, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window() (+5 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "property_widget.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 8 - "compare.py"
Cohesion: 0.05
Nodes (23): channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+15 more)

### Community 10 - "pytest"
Cohesion: 0.06
Nodes (30): Focus, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), connect_simulated() (+22 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.13
Nodes (6): _check_ao(), _check_waveform(), SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "make_application"
Cohesion: 0.14
Nodes (7): App, make_application(), _role_names(), make_window(), make(), two_roles(), window()

### Community 20 - "d_a_sync.py"
Cohesion: 0.17
Nodes (8): main(), measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1(), main()

### Community 21 - "Instrument"
Cohesion: 0.16
Nodes (3): Instrument, Lamp, PerfectFocus

### Community 22 - "test_theme_switch.py"
Cohesion: 0.18
Nodes (6): plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.20
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.22
Nodes (4): range_text(), set_choices(), LampPanel, set_status()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "test_stop.py"
Cohesion: 0.10
Nodes (8): Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (9): _describe(), job(), _serial_core(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "instruments.py"
Cohesion: 0.15
Nodes (6): connect(), FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice

### Community 33 - "_check_waveform"
Cohesion: 0.08
Nodes (5): DeviceLost, MyDaq, _short(), _sweep(), test_noise()

### Community 34 - "signal_tab.py"
Cohesion: 0.15
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 35 - "PlotWidget"
Cohesion: 0.18
Nodes (3): PlotWidget, TimeTaggerPage, Ui_TimeTaggerPage

### Community 36 - "test_app.py"
Cohesion: 0.10
Nodes (11): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+3 more)

### Community 38 - "ConnectPanel"
Cohesion: 0.09
Nodes (9): ConnectPanel, done(), failed(), ConnectPanel, done(), failed(), done(), failed() (+1 more)

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+17 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 46 - "LightSession"
Cohesion: 0.11
Nodes (4): LightSession, failed(), failed(), show_error()

### Community 47 - "test_coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 52 - "test_requirements.py"
Cohesion: 0.18
Nodes (6): missing_requirements(), _nidaqmx_problem(), driver(), test_nidaqmx_driver_broken(), test_nidaqmx_driver_not_installed(), test_nothing_missing()

### Community 54 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 55 - "test_coolled_page.py"
Cohesion: 0.25
Nodes (12): connect(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected(), test_pod_lock_and_read_now() (+4 more)

### Community 56 - "QWidget"
Cohesion: 0.12
Nodes (4): _block_wheel(), FloatSpinBox, IntSpinBox, _WheelBlocker

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.12
Nodes (5): core(), Shutter, test_property_widget_refuses_a_missing_property(), test_shutter_widget_opens_and_closes(), Turret

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 60 - "make_application"
Cohesion: 0.25
Nodes (3): debug_page(), page(), real_page()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "test_style.py"
Cohesion: 0.24
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (22): _bins(), _check_trigger(), _library(), list_taggers(), open_tagger(), SimulatedTagger, TimeTaggerDevice, connect() (+14 more)

### Community 65 - "show_error"
Cohesion: 0.09
Nodes (6): Outputs, show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel

### Community 67 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 68 - "test_mydaq_analog.py"
Cohesion: 0.14
Nodes (9): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_sine_waveform() (+1 more)

### Community 69 - "test_scan_axes.py"
Cohesion: 0.16
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "test_inputs.py"
Cohesion: 0.16
Nodes (7): ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 74 - "app.py"
Cohesion: 0.08
Nodes (12): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), plot_beam_path(), colors(), save_choice() (+4 more)

### Community 75 - "tab.py"
Cohesion: 0.29
Nodes (4): DeviceWidgetsPanel, _property_widget(), factory(), turrets_panel()

### Community 76 - "_Aligner"
Cohesion: 0.07
Nodes (25): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused (+17 more)

### Community 77 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 79 - ".__init__"
Cohesion: 0.06
Nodes (7): DeviceCheck, DevicesTab, SelectorTab, ThemeSwitch, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 82 - "ScopeSession"
Cohesion: 0.09
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 83 - "get_scan"
Cohesion: 0.22
Nodes (6): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, test_each_axis_stays_on_its_own_output(), test_unknown_direction_is_refused()

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 85 - "LightPanel"
Cohesion: 0.21
Nodes (3): AllPanel, LightPanel, Ui_CoolLEDAllPanel

### Community 86 - "set_quietly"
Cohesion: 0.24
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 87 - "CoolLEDPage"
Cohesion: 0.21
Nodes (3): CoolLEDPage, Ui_CoolLEDPage, page()

### Community 88 - "PlotCanvas"
Cohesion: 0.15
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 89 - "test_microscope_tab.py"
Cohesion: 0.14
Nodes (7): tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_shutter_buttons_write_to_the_vcm_d1(), test_startup_needs_the_hub(), test_write_panels_disabled_while_disconnected()

### Community 90 - "loopback.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 91 - "mydaq.py"
Cohesion: 0.09
Nodes (6): device_kind(), find_devices(), list_devices(), open_device(), wiring(), Micro-Manager drivers

### Community 93 - "time"
Cohesion: 0.07
Nodes (28): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+20 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 96 - "main.py"
Cohesion: 0.24
Nodes (4): parse_args(), main(), test_debug_option(), test_missing_requirements_stop_the_app()

### Community 98 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 802 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LightSession` connect `LightSession` to `Relay`, `coolled/session.py`, `pyside6_qtwidgets`, `CoolLEDPage`, `Worker`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ChannelPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.06568832983927324 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `show_error`, `signal_tab.py`, `ChannelPanel`, `pyside6_qtwidgets`, `ConnectPanel`, `tab.py`, `shutter_panel.py`, `.__init__`, `DevicePanel`, `make_application`, `imaging/page.py`, `ConnectPanel`, `PlotCanvas`, `mydaq.py`, `app.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.1365079365079365 - nodes in this community are weakly interconnected._
- **Why does `PE4000` connect `PE4000` to `Channel`, `microscope.py`, `SimulatedSerial`, `test_coolled.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07948717948717948 - nodes in this community are weakly interconnected._