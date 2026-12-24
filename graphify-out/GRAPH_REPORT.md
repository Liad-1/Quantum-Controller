# Graph Report - Quantum-Controller  (2026-12-24)

## Corpus Check
- 147 files · ~64,256 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 38 file(s) not represented in the graph (top: .ui 24, .pyi 4, (none) 3)

## Summary
- 2059 nodes · 4083 edges · 112 communities (71 shown, 41 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 264 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `8d4d4d2e`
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
- TRANSFER view ("Sent vs received")
- LoopbackPanel
- test_imaging.py
- SimulatedDaq
- Word Doc Generator
- Graphify Usage Rules
- ZStage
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
- PE4000
- microscope.py
- instruments.py
- qtbase.py
- time
- MyDaq
- signal_tab.py
- test_inputs.py
- test_app.py
- CoolLEDPage
- ConnectPanel
- Microscope
- settings.py
- PE4000
- ShuttersWidget
- README.md
- _Aligner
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
- test_style.py
- test_timetagger_page.py
- show_error
- Relay
- outputs_panel.py
- SelectorTab
- test_scan_axes.py
- FakeCore
- app.py
- Smaller issues
- Known problems
- property_widget.py
- pull_request_template.md
- DeviceCheck
- BoolCheckBox
- ChoiceComboBox
- ScopeSession
- get_scan
- create_inner_property_widget
- set_quietly
- compare.py
- .__init__
- PlotCanvas
- AllPanel
- numpy
- find_devices
- ReadOnlyLabel
- VCMD1
- SimulatedSerial
- UnitPanel
- ThemeSwitch
- DevicesTab
- Channel
- coolled.py
- test_stop.py
- LightPanel
- TimeTaggerDevice
- pytest
- GridPosition
- LiveComparison
- timetagger.py
- SimulatedTagger
- Stopped
- live_counts.py

## God Nodes (most connected - your core abstractions)
1. `set_status()` - 35 edges
2. `make_application()` - 32 edges
3. `MyDaq` - 32 edges
4. `PE4000` - 29 edges
5. `show_error()` - 26 edges
6. `PropertyWidget` - 25 edges
7. `PE4000` - 24 edges
8. `DevicePropertyTable` - 24 edges
9. `ScopeSession` - 24 edges
10. `DeviceSession` - 23 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `2. Module dependencies` --references--> `Stopped`  [INFERRED]
  docs/architecture.md → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (112 total, 41 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.13
Nodes (3): DeviceSession, 7. A lost Time Tagger still shows as connected, page()

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (16): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+8 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "FocusPanel"
Cohesion: 0.05
Nodes (11): FocusPanel, _apply_theme(), PropertiesPanel, ShutterPanel, MicroscopeTab, Ui_DeviceWidgetsPanel, Ui_FocusPanel, Ui_LampPanel (+3 more)

### Community 4 - "ChannelPanel"
Cohesion: 0.11
Nodes (11): SignalTab, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape(), test_invalid_number_shows_error_on_enter() (+3 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "property_widget.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "test_imaging.py"
Cohesion: 0.15
Nodes (19): connect_simulated(), long_signal(), small_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero() (+11 more)

### Community 11 - "SimulatedDaq"
Cohesion: 0.13
Nodes (6): _check_ao(), _check_waveform(), SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 12 - "Word Doc Generator"
Cohesion: 0.16
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "ChannelPanel"
Cohesion: 0.11
Nodes (3): ChannelPanel, Outputs, Ui_ChannelPanel

### Community 20 - "d_a_sync.py"
Cohesion: 0.12
Nodes (9): main(), measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1(), main() (+1 more)

### Community 21 - "Instrument"
Cohesion: 0.11
Nodes (3): Instrument, Lamp, PerfectFocus

### Community 22 - "test_theme_switch.py"
Cohesion: 0.15
Nodes (7): PlotWidget, plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): daq(), dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.09
Nodes (9): range_text(), ScopePanel, set_choices(), DeviceWidgetsPanel, _property_widget(), factory(), turrets_panel(), LampPanel (+1 more)

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (12): _check_config(), connect(), find_mm(), load_config(), attempt(), fail(), initialize_all(), new_core() (+4 more)

### Community 30 - "instruments.py"
Cohesion: 0.21
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 31 - "qtbase.py"
Cohesion: 0.07
Nodes (7): show_error(), show_error(), show_error(), Worker, open_device(), wiring(), Micro-Manager drivers

### Community 32 - "time"
Cohesion: 0.17
Nodes (14): demo_analogue(), demo_channels(), demo_global(), demo_global_intensity(), demo_info(), demo_intensity(), demo_live(), demo_load() (+6 more)

### Community 33 - "MyDaq"
Cohesion: 0.08
Nodes (5): DeviceLost, MyDaq, _short(), _sweep(), test_noise()

### Community 34 - "signal_tab.py"
Cohesion: 0.14
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 35 - "test_inputs.py"
Cohesion: 0.16
Nodes (7): ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (19): App, parse_args(), _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down() (+11 more)

### Community 37 - "CoolLEDPage"
Cohesion: 0.21
Nodes (3): CoolLEDPage, Ui_CoolLEDPage, page()

### Community 38 - "ConnectPanel"
Cohesion: 0.10
Nodes (9): ConnectPanel, done(), failed(), ConnectPanel, done(), failed(), done(), failed() (+1 more)

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (26): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+18 more)

### Community 41 - "PE4000"
Cohesion: 0.12
Nodes (3): _check(), _level(), PE4000

### Community 45 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 46 - "LightSession"
Cohesion: 0.11
Nodes (3): LightSession, failed(), failed()

### Community 47 - "test_coolled.py"
Cohesion: 0.14
Nodes (7): open_pe4000(), test_bad_intensity_sends_nothing(), test_open_checks_the_model_and_sets_a_known_state(), test_open_refuses_another_device(), _answer(), test_open_without_a_unit_says_what_to_check(), unit()

### Community 48 - "gui/conftest.py"
Cohesion: 0.20
Nodes (4): set_theme(), save_choice(), errors(), theme_file()

### Community 52 - "driver_problem"
Cohesion: 0.21
Nodes (6): driver_problem(), driver(), test_driver_broken(), test_driver_not_installed(), test_no_driver_on_macos(), test_nothing_missing()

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
Cohesion: 0.19
Nodes (8): make_application(), WaveformGeneratorPage, debug_page(), page(), real_page(), test_shutdown_stops_the_output(), test_without_driver_debug_mode_keeps_the_simulated_device(), test_without_driver_the_page_is_greyed_out_and_says_why()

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
Cohesion: 0.15
Nodes (12): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts() (+4 more)

### Community 65 - "show_error"
Cohesion: 0.08
Nodes (6): CountsPanel, TimeTaggerPage, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 69 - "test_scan_axes.py"
Cohesion: 0.14
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 71 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 74 - "app.py"
Cohesion: 0.08
Nodes (7): apply_style(), make_palette(), make_stylesheet(), _windows_changed(), colors(), system_is_light(), use()

### Community 75 - "Smaller issues"
Cohesion: 0.29
Nodes (7): 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, Smaller issues

### Community 76 - "Known problems"
Cohesion: 0.15
Nodes (12): SerialPort, 2. Focus has no limit set in the app, 3. Pull requests into `master` merge themselves, 4. Running the workflow by hand merges and deletes the branch, 5. Hardware calls can freeze the window, 6. Disconnecting hides a failure to set the outputs to 0 V, 8. Most of the program logs nothing, Fix first (+4 more)

### Community 77 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 82 - "ScopeSession"
Cohesion: 0.05
Nodes (14): _describe(), ScopeSession, job(), failed(), tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_lamp_greyed_out_when_it_failed_to_load() (+6 more)

### Community 83 - "get_scan"
Cohesion: 0.14
Nodes (8): plot_beam_path(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), test_each_axis_stays_on_its_own_output(), test_unknown_direction_is_refused()

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 85 - "set_quietly"
Cohesion: 0.20
Nodes (4): set_quietly(), ChannelPanel, _note(), Ui_CoolLEDChannelPanel

### Community 86 - "compare.py"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 88 - "PlotCanvas"
Cohesion: 0.17
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 90 - "numpy"
Cohesion: 0.10
Nodes (15): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), _analyze_sine(), test_channel_counts() (+7 more)

### Community 91 - "find_devices"
Cohesion: 0.29
Nodes (4): device_kind(), find_devices(), list_devices(), test_package_missing()

### Community 93 - "VCMD1"
Cohesion: 0.21
Nodes (10): demo_aux(), demo_exposures(), demo_gate(), demo_open_close(), demo_open_reset(), demo_pulse_train(), demo_trigger(), demo_trigger_reset() (+2 more)

### Community 94 - "SimulatedSerial"
Cohesion: 0.21
Nodes (4): SimulatedSerial, test_a_reply_that_never_comes_times_out(), test_a_slow_reply_is_waited_for(), slow_reply()

### Community 98 - "Channel"
Cohesion: 0.28
Nodes (5): Channel, parse_css(), test_analogue_outputs_and_pod_are_remembered(), test_parse_css(), test_set_channel_keeps_the_other_settings()

### Community 100 - "coolled.py"
Cohesion: 0.20
Nodes (5): find_ports(), _port_present(), _serial_core(), unload_all(), light()

### Community 101 - "test_stop.py"
Cohesion: 0.06
Nodes (9): DaqError, Stopped, overlaps(), Overlaps, test_the_two_cores_take_turns(), scope(), daq(), FakeTask (+1 more)

### Community 105 - "pytest"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 110 - "timetagger.py"
Cohesion: 0.20
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 111 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 114 - "Stopped"
Cohesion: 0.29
Nodes (5): TE2000Hub, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 818 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `set_status`, `Relay`, `FocusPanel`, `qtbase.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12857142857142856 - nodes in this community are weakly interconnected._
- **Why does `LightSession` connect `LightSession` to `Relay`, `coolled.py`, `CoolLEDPage`, `pyside6_qtwidgets`, `qtbase.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `FocusPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.051715309779825906 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `DevicesTab`, `signal_tab.py`, `FocusPanel`, `test_app.py`, `pyside6_qtwidgets`, `ConnectPanel`, `ChannelPanel`, `app.py`, `DevicePanel`, `imaging/page.py`, `ChannelPanel`, `ConnectPanel`, `qtbase.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Should `ChannelPanel` be split into smaller, more focused modules?**
  _Cohesion score 0.10606060606060606 - nodes in this community are weakly interconnected._