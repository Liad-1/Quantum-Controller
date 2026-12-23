# Graph Report - Quantum-Controller  (2026-12-23)

## Corpus Check
- 124 files · ~54,200 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ui 18, .pyi 4, (none) 3)

## Summary
- 1729 nodes · 3364 edges · 99 communities (53 shown, 46 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 216 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `97a6d39b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- test_waveform_generator_page.py
- DcPanel
- FocusPanel
- ChannelPanel
- digital/conftest.py
- app.py
- LoopbackPanel
- test_imaging.py
- pytest
- Word Doc Generator
- Graphify Usage Rules
- ._try_update_from_core
- tests
- DevicePropertyTable
- loopback.py
- test_mydaq_analog.py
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
- _check_waveform
- FakeCore
- Outputs
- get_scan
- App
- test_app.py
- ZStage
- SettingsPanel
- Microscope
- settings.py
- TimeTaggerDevice
- ShuttersWidget
- _Aligner
- test_mm_widgets.py
- ConnectPanel
- signal_tab.py
- .write
- PropertyWidget
- DevicePanel
- TitlePage
- time
- .__init__
- PropertiesPanel
- PlotCanvas
- QWidget
- Shutter
- WaveformGeneratorPage
- tab.py
- make_application
- steps
- updates
- test_style.py
- test_timetagger_page.py
- compare.py
- Relay
- MyDaq
- d_a_sync.py
- test_scan_axes.py
- .read_ai
- app.py
- load_config
- driver_problem
- property_widget.py
- pull_request_template.md
- .__init__
- BoolCheckBox
- ChoiceComboBox
- make_application
- .set_dc
- create_inner_property_widget
- PPropValueWidget
- timetagger.py
- SimulatedTagger
- StringLineEdit
- MicroscopeTab
- .start
- ReadOnlyLabel
- live_counts.py
- .zero
- ThemeSwitch
- DevicesTab
- test_startup_check_reports_every_device

## God Nodes (most connected - your core abstractions)
1. `MyDaq` - 32 edges
2. `set_status()` - 31 edges
3. `make_application()` - 30 edges
4. `PropertyWidget` - 28 edges
5. `ScopeSession` - 27 edges
6. `DevicePropertyTable` - 26 edges
7. `show_error()` - 24 edges
8. `SimulatedDaq` - 23 edges
9. `ShuttersWidget` - 20 edges
10. `Instrument` - 20 edges

## Surprising Connections (you probably didn't know these)
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `9. Much of the core logic has no direct tests` --references--> `load_config()`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (99 total, 46 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.14
Nodes (3): DeviceSession, open_device(), 7. A lost Time Tagger still shows as connected

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.15
Nodes (18): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+10 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "ChannelPanel"
Cohesion: 0.07
Nodes (12): ChannelPanel, SignalTab, Ui_ChannelPanel, _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_build_waveform_shape() (+4 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 10 - "test_imaging.py"
Cohesion: 0.09
Nodes (22): ImagingPage, Ui_ImagingPage, connect_simulated(), long_signal(), page(), small_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out() (+14 more)

### Community 11 - "pytest"
Cohesion: 0.06
Nodes (17): ai_channels(), SimulatedDaq, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected() (+9 more)

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "loopback.py"
Cohesion: 0.15
Nodes (7): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), wiring()

### Community 20 - "test_mydaq_analog.py"
Cohesion: 0.24
Nodes (6): test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range()

### Community 21 - "Instrument"
Cohesion: 0.12
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "test_theme_switch.py"
Cohesion: 0.14
Nodes (8): PlotWidget, Ui_SignalTab, plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (8): daq(), dc_sweep(), device(), loop(), low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 25 - "set_status"
Cohesion: 0.15
Nodes (7): range_text(), ScopePanel, set_choices(), FocusPanel, LampPanel, set_status(), test_write_panels_disabled_while_disconnected()

### Community 26 - "TaggerSession"
Cohesion: 0.11
Nodes (3): Worker, TaggerSession, open_tagger()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "test_stop.py"
Cohesion: 0.09
Nodes (9): DaqError, Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture, daq(), FakeTask (+1 more)

### Community 29 - "microscope.py"
Cohesion: 0.16
Nodes (7): _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "StateDevice"
Cohesion: 0.15
Nodes (5): FilterBlock, Nosepiece, OpticalPath, StateDevice, Turret

### Community 32 - "FakeCore"
Cohesion: 0.16
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 34 - "get_scan"
Cohesion: 0.14
Nodes (9): show_error(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers, main(), test_each_axis_stays_on_its_own_output() (+1 more)

### Community 35 - "App"
Cohesion: 0.15
Nodes (6): App, _role_names(), make_window(), make(), two_roles(), window()

### Community 36 - "test_app.py"
Cohesion: 0.10
Nodes (11): parse_args(), _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option(), test_debug_puts_the_signal_configuration_in_the_generator(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+3 more)

### Community 38 - "SettingsPanel"
Cohesion: 0.08
Nodes (6): CountsPanel, TimeTaggerPage, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (26): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+18 more)

### Community 44 - "_Aligner"
Cohesion: 0.18
Nodes (6): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 9. Much of the core logic has no direct tests, Testing

### Community 45 - "test_mm_widgets.py"
Cohesion: 0.20
Nodes (5): device_icon(), icon(), test_every_icon_file_draws(), test_property_widget_refuses_a_missing_property(), test_shutter_widget_opens_and_closes()

### Community 46 - "ConnectPanel"
Cohesion: 0.16
Nodes (6): ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel

### Community 47 - "signal_tab.py"
Cohesion: 0.14
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 48 - ".write"
Cohesion: 0.13
Nodes (5): _describe(), job(), failed(), show_error(), core()

### Community 52 - "time"
Cohesion: 0.25
Nodes (3): main(), main(), main()

### Community 54 - "PropertiesPanel"
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 55 - "PlotCanvas"
Cohesion: 0.11
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 59 - "tab.py"
Cohesion: 0.22
Nodes (7): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), factory(), turrets_panel()

### Community 60 - "make_application"
Cohesion: 0.18
Nodes (5): WaveformGeneratorPage, debug_page(), page(), real_page(), test_without_driver_the_page_is_greyed_out_and_says_why()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 63 - "test_style.py"
Cohesion: 0.21
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.15
Nodes (12): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts() (+4 more)

### Community 65 - "compare.py"
Cohesion: 0.05
Nodes (24): plot_beam_path(), channel_color(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short() (+16 more)

### Community 68 - "d_a_sync.py"
Cohesion: 0.21
Nodes (7): _check_ao(), measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.14
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 74 - "app.py"
Cohesion: 0.09
Nodes (11): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), colors(), save_choice(), system_is_light() (+3 more)

### Community 75 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 76 - "driver_problem"
Cohesion: 0.05
Nodes (31): SerialPort, device_kind(), driver_problem(), find_devices(), list_devices(), 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective (+23 more)

### Community 82 - "make_application"
Cohesion: 0.08
Nodes (7): make_application(), ScopeSession, tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors(), test_session_wait_abandons_the_callback()

### Community 86 - "timetagger.py"
Cohesion: 0.20
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 87 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 89 - "MicroscopeTab"
Cohesion: 0.12
Nodes (6): MicroscopeTab, Ui_MicroscopeTab, TE2000Hub, test_jog_is_relative(), test_startup_needs_the_hub(), fake_open()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 703 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `DevicesTab`, `Outputs`, `get_scan`, `App`, `ChannelPanel`, `pyside6_qtwidgets`, `app.py`, `test_imaging.py`, `ConnectPanel`, `signal_tab.py`, `DevicePanel`, `ConnectPanel`, `PlotCanvas`, `WaveformGeneratorPage`, `tab.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `MyDaq` (e.g. with `16. The app and the hardware tests can still disturb each other` and `daq()`) actually correct?**
  _`MyDaq` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `PropertyWidget` connect `PropertyWidget` to `property_widget.py`, `test_mm_widgets.py`, `._try_update_from_core`, `DevicePropertyTable`, `create_inner_property_widget`, `QWidget`, `tab.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Should `test_waveform_generator_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14855072463768115 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `get_scan` to `Outputs`, `DcPanel`, `ChannelPanel`, `pyside6_qtwidgets`, `SettingsPanel`, `LoopbackPanel`, `signal_tab.py`, `.write`, `loopback.py`, `PlotCanvas`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._