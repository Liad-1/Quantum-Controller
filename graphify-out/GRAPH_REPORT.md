# Graph Report - parallel-work  (2026-12-24)

## Corpus Check
- 153 files · ~68,917 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .ui 24, (none) 5, .pyi 4)

## Summary
- 2208 nodes · 4360 edges · 126 communities (77 shown, 49 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 300 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `9d7e8ba3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- time
- test_waveform_generator_page.py
- DcPanel
- PropertiesPanel
- coolled/page.py
- digital/conftest.py
- property_widget.py
- .__init__
- LoopbackPanel
- test_imaging.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- test_microscope_tab.py
- tests
- DevicePropertyTable
- SignalTab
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
- find_devices
- .command
- MyDaq
- build_ui.py
- .send
- test_app.py
- set_quietly
- ConnectPanel
- Microscope
- settings.py
- PE4000
- ShuttersWidget
- ZStage
- TangoStage
- LightSession
- test_coolled.py
- instruments.py
- PropertyWidget
- DevicePanel
- MyDaq
- driver_problem
- .__init__
- SelectorTab
- test_coolled_page.py
- QWidget
- test_mm_widgets.py
- Known problems
- UniblitzShutter
- axis_channels
- steps
- updates
- ScopePanel
- .open
- show_error
- Relay
- ConnectPanel
- outputs.py
- test_scan_axes.py
- FakeCore
- theme.py
- DeviceCheck
- main.py
- property_widget.py
- pull_request_template.md
- TRANSFER view ("Sent vs received")
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- gui/app.py
- create_inner_property_widget
- LightPanel
- compare.py
- _Aligner
- PlotCanvas
- FocusPanel
- numpy
- MicroscopeTab
- ReadOnlyLabel
- VCMD1
- SimulatedSerial
- load_config
- GridPosition
- Installing the lab PC runner hook
- Channel
- App
- coolled/session.py
- test_stop.py
- all_panel.py
- Marzhauser/test.py
- TitlePage
- pytest
- reviews
- test_timetagger_page.py
- Worker
- timetagger.py
- .set_dc
- FakeTango
- set_status
- daq
- TE2000Hub
- argparse
- .read_ai
- Smaller issues
- test_stop.py
- .__init__
- ThemeSwitch
- GUI

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 35 edges
2. `make_application()` - 33 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `TangoStage` - 27 edges
6. `PropertyWidget` - 27 edges
7. `ScopeSession` - 27 edges
8. `show_error()` - 26 edges
9. `DevicePropertyTable` - 24 edges
10. `PE4000` - 24 edges

## Surprising Connections (you probably didn't know these)
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `9. Much of the core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `9. Much of the core logic has no direct tests` --references--> `_find_start()`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (126 total, 49 thin omitted)

### Community 0 - "time"
Cohesion: 0.21
Nodes (15): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+7 more)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.09
Nodes (24): connect(), debug_page(), enabled_kinds(), finish(), ni_device(), page(), real_page(), test_a_channel_can_send_a_scan() (+16 more)

### Community 3 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 4 - "coolled/page.py"
Cohesion: 0.15
Nodes (4): CoolLEDPage, UnitPanel, Ui_CoolLEDPage, Ui_CoolLEDUnitPanel

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "property_widget.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 10 - "test_imaging.py"
Cohesion: 0.06
Nodes (24): ImagingPage, DeviceSession, Ui_ImagingPage, 7. A lost Time Tagger still shows as connected, connect_simulated(), long_signal(), page(), small_signal() (+16 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.08
Nodes (9): ai_channels(), SimulatedDaq, FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs() (+1 more)

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 14 - "test_microscope_tab.py"
Cohesion: 0.11
Nodes (10): make_application(), tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_shutter_buttons_write_to_the_vcm_d1() (+2 more)

### Community 15 - "tests"
Cohesion: 0.05
Nodes (36): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+28 more)

### Community 19 - "SignalTab"
Cohesion: 0.06
Nodes (14): ChannelPanel, SignalTab, Ui_ChannelPanel, Ui_SignalTab, signal_options(), _manual_signal_with_amplitude(), _radio(), tab() (+6 more)

### Community 20 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 21 - "Instrument"
Cohesion: 0.10
Nodes (4): Instrument, Lamp, PerfectFocus, SerialPort

### Community 22 - "test_theme_switch.py"
Cohesion: 0.09
Nodes (11): PlotWidget, plot_ao_outputs(), load_choice(), plot(), test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors(), test_choice_is_remembered() (+3 more)

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 25 - "set_status"
Cohesion: 0.17
Nodes (5): range_text(), set_choices(), LampPanel, set_status(), Ui_LampPanel

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "env"
Cohesion: 0.09
Nodes (21): GH_TOKEN, OPENER, OWNER, PR, SENDER, name, runs-on, steps (+13 more)

### Community 29 - "microscope.py"
Cohesion: 0.11
Nodes (11): _describe(), job(), _serial_core(), _check_config(), connect(), find_mm(), new_core(), open_microscope() (+3 more)

### Community 31 - "find_devices"
Cohesion: 0.29
Nodes (4): device_kind(), find_devices(), list_devices(), test_package_missing()

### Community 34 - "build_ui.py"
Cohesion: 0.22
Nodes (8): test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console(), build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 36 - "test_app.py"
Cohesion: 0.09
Nodes (12): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_puts_the_signal_configuration_in_the_generator(), test_light_source_lists_the_coolled(), test_only_the_generator_kind_connected_is_available(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+4 more)

### Community 37 - "set_quietly"
Cohesion: 0.20
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 38 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 39 - "Microscope"
Cohesion: 0.15
Nodes (4): Microscope, test_the_two_cores_take_turns(), light(), scope()

### Community 40 - "settings.py"
Cohesion: 0.07
Nodes (18): open_device(), apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair() (+10 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 47 - "test_coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 48 - "instruments.py"
Cohesion: 0.21
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 50 - "DevicePanel"
Cohesion: 0.08
Nodes (4): DevicePanel, connect(), WaveformGeneratorPage, Ui_WaveformGeneratorPage

### Community 51 - "MyDaq"
Cohesion: 0.16
Nodes (3): MyDaq, _short(), Loopback

### Community 52 - "driver_problem"
Cohesion: 0.21
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

### Community 55 - "test_coolled_page.py"
Cohesion: 0.19
Nodes (13): connect(), page(), settle(), test_a_failed_command_is_shown(), test_all_channel_buttons(), test_channel_buttons(), test_outputs(), test_panels_are_greyed_out_until_connected() (+5 more)

### Community 56 - "QWidget"
Cohesion: 0.12
Nodes (4): _block_wheel(), FloatSpinBox, IntSpinBox, _WheelBlocker

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.12
Nodes (5): core(), Shutter, test_property_widget_refuses_a_missing_property(), test_shutter_widget_opens_and_closes(), Turret

### Community 58 - "Known problems"
Cohesion: 0.20
Nodes (10): 2. Focus has no limit set in the app, 4. Running the workflow by hand merges and deletes the branch, 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 8. Most of the program logs nothing, Fix first, Known problems, Missing features (+2 more)

### Community 59 - "UniblitzShutter"
Cohesion: 0.21
Nodes (5): UniblitzShutter, FakeCore, test_open_and_close_bytes(), test_open_must_be_a_bool(), test_read_reports_the_last_command()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "ScopePanel"
Cohesion: 0.17
Nodes (3): ScopePanel, ShutterPanel, Ui_ShutterPanel

### Community 64 - ".open"
Cohesion: 0.22
Nodes (3): failed(), failed(), show_error()

### Community 65 - "show_error"
Cohesion: 0.09
Nodes (6): Outputs, show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel

### Community 67 - "ConnectPanel"
Cohesion: 0.17
Nodes (4): ConnectPanel, done(), failed(), Ui_DevicePanel

### Community 68 - "outputs.py"
Cohesion: 0.19
Nodes (4): closest_option(), loop_samples(), make_signal(), make_wave()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.17
Nodes (9): _range_text(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_labels_name_the_channel() (+1 more)

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 74 - "theme.py"
Cohesion: 0.07
Nodes (12): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), plot_beam_path(), colors(), save_choice() (+4 more)

### Community 76 - "main.py"
Cohesion: 0.16
Nodes (5): Application, parse_args(), main(), test_debug_option(), test_missing_driver_still_opens_the_app()

### Community 77 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 79 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 82 - "ScopeSession"
Cohesion: 0.09
Nodes (4): ScopeSession, failed(), show_error(), test_session_wait_abandons_the_callback()

### Community 83 - "gui/app.py"
Cohesion: 0.08
Nodes (11): _check_settings(), DaqError, Stopped, wiring(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError (+3 more)

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 85 - "LightPanel"
Cohesion: 0.17
Nodes (3): LightPanel, OutputsPanel, Ui_CoolLEDOutputsPanel

### Community 86 - "compare.py"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 87 - "_Aligner"
Cohesion: 0.22
Nodes (4): _Aligner, 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 88 - "PlotCanvas"
Cohesion: 0.13
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 90 - "numpy"
Cohesion: 0.09
Nodes (17): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), _check_ao(), _find_start() (+9 more)

### Community 91 - "MicroscopeTab"
Cohesion: 0.16
Nodes (4): _property_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 93 - "VCMD1"
Cohesion: 0.21
Nodes (10): demo_aux(), demo_exposures(), demo_gate(), demo_open_close(), demo_open_reset(), demo_pulse_train(), demo_trigger(), demo_trigger_reset() (+2 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.23
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 95 - "load_config"
Cohesion: 0.31
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 97 - "Installing the lab PC runner hook"
Cohesion: 0.22
Nodes (8): 1. Download the script and check it, 2. Lock the folder, 3. Point the runner at the script, 4. Restart the runner, 5. Check that it works, If something goes wrong, Installing the lab PC runner hook, When the script changes

### Community 98 - "Channel"
Cohesion: 0.24
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 99 - "App"
Cohesion: 0.15
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

### Community 105 - "pytest"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 106 - "reviews"
Cohesion: 0.25
Nodes (7): enabled, reviews, auto_review, commit_status, path_filters, review_progress, review_status

### Community 108 - "test_timetagger_page.py"
Cohesion: 0.05
Nodes (21): TimeTaggerPage, Ui_TimeTaggerPage, _bins(), _check_trigger(), SimulatedTagger, TimeTaggerDevice, connect(), page() (+13 more)

### Community 110 - "timetagger.py"
Cohesion: 0.17
Nodes (3): _library(), list_taggers(), open_tagger()

### Community 113 - "set_status"
Cohesion: 0.23
Nodes (3): DeviceWidgetsPanel, factory(), Ui_DeviceWidgetsPanel

### Community 115 - "TE2000Hub"
Cohesion: 0.29
Nodes (5): TE2000Hub, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

### Community 116 - "argparse"
Cohesion: 0.15
Nodes (4): main(), main(), main(), main()

### Community 117 - ".read_ai"
Cohesion: 0.20
Nodes (5): test_a_slow_search_keeps_the_window_responsive(), slow(), _analyze_sine(), test_noise(), test_sine_waveform()

### Community 118 - "Smaller issues"
Cohesion: 0.29
Nodes (7): 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, Smaller issues

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 890 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropertyWidget` connect `PropertyWidget` to `property_widget.py`, `DevicePropertyTable`, `create_inner_property_widget`, `QWidget`, `test_mm_widgets.py`, `MicroscopeTab`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09009009009009009 - nodes in this community are weakly interconnected._
- **Should `coolled/page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1471861471861472 - nodes in this community are weakly interconnected._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07948717948717948 - nodes in this community are weakly interconnected._
- **Should `property_widget.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12681159420289856 - nodes in this community are weakly interconnected._
- **Should `LoopbackPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.10153846153846154 - nodes in this community are weakly interconnected._