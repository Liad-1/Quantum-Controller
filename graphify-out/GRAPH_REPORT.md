# Graph Report - Quantum-Controller  (2026-12-22)

## Corpus Check
- 122 files · ~51,846 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ui 18, .pyi 4, (none) 3)

## Summary
- 1670 nodes · 3220 edges · 88 communities (53 shown, 35 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 195 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `8e13130c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_waveform_generator_page.py
- DcPanel
- FocusPanel
- test_signal_tab.py
- digital/conftest.py
- property_widget.py
- GridPosition
- LoopbackPanel
- loopback_panel.py
- test_imaging.py
- Word Doc Generator
- Graphify Usage Rules
- Worker
- tests
- DevicePropertyTable
- test_timetagger_page.py
- .read_ai
- Instrument
- test_theme_switch.py
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- StateDevice
- pytest
- app.py
- MyDaq
- get_scan
- test_style.py
- test_app.py
- ZStage
- SettingsPanel
- Microscope
- settings.py
- SimulatedTagger
- ShuttersWidget
- README.md
- load_config
- DevicePanel
- signal_tab.py
- ScopeSession
- PropertyWidget
- make_application
- imaging/page.py
- .write
- .__init__
- PropertiesPanel
- qtbase.py
- QWidget
- test_mm_widgets.py
- test_startup_needs_the_hub
- tab.py
- make_application
- steps
- updates
- StringLineEdit
- timetagger.py
- _Aligner
- _sweep
- LampPanel
- d_a_sync.py
- _WheelBlocker
- test_microscope_tab.py
- theme.py
- time
- _Aligner
- property_widget.py
- pull_request_template.md
- .__init__
- BoolCheckBox
- ChoiceComboBox
- _analyze_sine
- create_inner_property_widget
- ReadOnlyLabel
- ScopePanel
- Ui_DeviceWidgetsPanel
- mydaq.py

## God Nodes (most connected - your core abstractions)
1. `MyDaq` - 32 edges
2. `set_status()` - 29 edges
3. `make_application()` - 27 edges
4. `ScopeSession` - 27 edges
5. `PropertyWidget` - 27 edges
6. `DevicePropertyTable` - 24 edges
7. `show_error()` - 24 edges
8. `SimulatedDaq` - 21 edges
9. `Instrument` - 20 edges
10. `get_scan()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (88 total, 35 thin omitted)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (17): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.06
Nodes (14): ChannelPanel, Outputs, SignalTab, Ui_ChannelPanel, Ui_SignalTab, _manual_signal_with_amplitude(), _radio(), tab() (+6 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.06
Nodes (22): missing_requirements(), _nidaqmx_problem(), ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig (+14 more)

### Community 7 - "property_widget.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 8 - "GridPosition"
Cohesion: 0.05
Nodes (23): channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+15 more)

### Community 10 - "loopback_panel.py"
Cohesion: 0.13
Nodes (13): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), test_channel_counts(), test_channels_independent() (+5 more)

### Community 11 - "test_imaging.py"
Cohesion: 0.18
Nodes (14): connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_dc_steps_into_a_grid_without_zero() (+6 more)

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "test_timetagger_page.py"
Cohesion: 0.19
Nodes (10): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts(), test_missing_library_is_explained() (+2 more)

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "test_theme_switch.py"
Cohesion: 0.16
Nodes (7): PlotWidget, plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.17
Nodes (6): daq(), dc_sweep(), device(), low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 26 - "TaggerSession"
Cohesion: 0.12
Nodes (3): Relay, TaggerSession, open_tagger()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "test_stop.py"
Cohesion: 0.11
Nodes (8): Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "StateDevice"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 31 - "pytest"
Cohesion: 0.06
Nodes (15): Focus, SimulatedDaq, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected() (+7 more)

### Community 32 - "app.py"
Cohesion: 0.11
Nodes (3): App, _role_names(), window()

### Community 34 - "get_scan"
Cohesion: 0.12
Nodes (9): parse_args(), show_error(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 35 - "test_style.py"
Cohesion: 0.12
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 36 - "test_app.py"
Cohesion: 0.09
Nodes (11): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices(), test_select_box_switches_instrument() (+3 more)

### Community 38 - "SettingsPanel"
Cohesion: 0.08
Nodes (6): CountsPanel, TimeTaggerPage, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 45 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 46 - "DevicePanel"
Cohesion: 0.07
Nodes (8): DevicePanel, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel, Ui_WaveformGeneratorPage

### Community 47 - "signal_tab.py"
Cohesion: 0.12
Nodes (6): plot_beam_path(), closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 48 - "ScopeSession"
Cohesion: 0.09
Nodes (4): ScopeSession, test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 50 - "make_application"
Cohesion: 0.22
Nodes (6): make_application(), make_window(), make(), two_roles(), page(), test_no_simulated_tagger_in_normal_mode()

### Community 55 - "qtbase.py"
Cohesion: 0.10
Nodes (5): follow_theme(), PlotCanvas, print_colors(), swap_colors(), Micro-Manager drivers

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.12
Nodes (5): core(), Shutter, test_property_widget_refuses_a_missing_property(), test_shutter_widget_opens_and_closes(), Turret

### Community 59 - "tab.py"
Cohesion: 0.22
Nodes (6): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

### Community 60 - "make_application"
Cohesion: 0.19
Nodes (4): WaveformGeneratorPage, debug_page(), page(), real_page()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "timetagger.py"
Cohesion: 0.12
Nodes (6): _bins(), _check_trigger(), _library(), list_taggers(), TimeTaggerDevice, test_real_driver_calls()

### Community 65 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 66 - "_sweep"
Cohesion: 0.16
Nodes (4): DeviceLost, loop(), Loopback, _sweep()

### Community 68 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 71 - "test_microscope_tab.py"
Cohesion: 0.14
Nodes (6): LampPanel, MicroscopeTab, Ui_MicroscopeTab, tab(), test_connect_failure_is_reported(), test_write_panels_disabled_while_disconnected()

### Community 74 - "theme.py"
Cohesion: 0.10
Nodes (11): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+3 more)

### Community 75 - "time"
Cohesion: 0.17
Nodes (4): main(), main(), main(), main()

### Community 76 - "_Aligner"
Cohesion: 0.11
Nodes (19): 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused, 15. `requirements.txt` mixes app, test and graphify packages, 16. The app and the hardware tests can still disturb each other, 1. The microscope's configuration file is missing, 2. Focus has no limit set in the app (+11 more)

### Community 79 - ".__init__"
Cohesion: 0.06
Nodes (7): DeviceCheck, DevicesTab, SelectorTab, ThemeSwitch, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 91 - "mydaq.py"
Cohesion: 0.13
Nodes (7): _check_ao(), _check_waveform(), device_kind(), find_devices(), list_devices(), open_device(), _short()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 684 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `get_scan`, `test_signal_tab.py`, `pyside6_qtwidgets`, `DevicePanel`, `.__init__`, `signal_tab.py`, `imaging/page.py`, `qtbase.py`, `ConnectPanel`, `tab.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `MyDaq` (e.g. with `16. The app and the hardware tests can still disturb each other` and `Loopback`) actually correct?**
  _`MyDaq` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05555555555555555 - nodes in this community are weakly interconnected._
- **Why does `PropertyWidget` connect `PropertyWidget` to `property_widget.py`, `DevicePropertyTable`, `create_inner_property_widget`, `QWidget`, `test_mm_widgets.py`, `tab.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.12912912912912913 - nodes in this community are weakly interconnected._
- **Why does `ShuttersWidget` connect `ShuttersWidget` to `test_mm_widgets.py`, `tab.py`, `property_widget.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._