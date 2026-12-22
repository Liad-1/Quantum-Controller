# Graph Report - Quantum-Controller  (2026-12-22)

## Corpus Check
- 125 files · ~53,792 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 32 file(s) not represented in the graph (top: .ui 18, .pyi 4, (none) 3)

## Summary
- 1723 nodes · 3331 edges · 92 communities (54 shown, 38 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 196 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `e1b3a766`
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
- pytest
- Word Doc Generator
- Graphify Usage Rules
- SignalTab
- tests
- DevicePropertyTable
- loopback.py
- test_mydaq_analog.py
- Instrument
- test_theme_switch.py
- ConnectPanel
- MyDaq
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- StateDevice
- test_inputs.py
- test_signal_tab.py
- Outputs
- get_scan
- GridPosition
- test_app.py
- ZStage
- SettingsPanel
- Microscope
- settings.py
- TimeTaggerDevice
- ShuttersWidget
- README.md
- LiveComparison
- ConnectPanel
- signal_tab.py
- .write
- PropertyWidget
- DevicePanel
- imaging/page.py
- time
- .__init__
- PropertiesPanel
- PlotCanvas
- QWidget
- test_mm_widgets.py
- WaveformGeneratorPage
- tab.py
- make_application
- steps
- updates
- test_style.py
- test_timetagger_page.py
- numpy
- Relay
- LampPanel
- d_a_sync.py
- test_scan_axes.py
- Ui_MicroscopeTab
- app.py
- .__init__
- _Aligner
- property_widget.py
- pull_request_template.md
- .__init__
- BoolCheckBox
- ChoiceComboBox
- make_application
- create_inner_property_widget
- timetagger.py
- SimulatedTagger
- ScopePanel
- test_startup_needs_the_hub
- Ui_DeviceWidgetsPanel
- mydaq.py
- ReadOnlyLabel
- live_counts.py

## God Nodes (most connected - your core abstractions)
1. `MyDaq` - 32 edges
2. `set_status()` - 29 edges
3. `PropertyWidget` - 27 edges
4. `ScopeSession` - 27 edges
5. `make_application()` - 27 edges
6. `DevicePropertyTable` - 24 edges
7. `show_error()` - 24 edges
8. `SimulatedDaq` - 23 edges
9. `LoopbackPanel` - 21 edges
10. `get_scan()` - 20 edges

## Surprising Connections (you probably didn't know these)
- `16. The app and the hardware tests can still disturb each other` --references--> `MyDaq`  [INFERRED]
  PROBLEMS.md → app/hardware/mydaq.py
- `8. Most of the program logs nothing` --references--> `start_log()`  [INFERRED]
  PROBLEMS.md → app/settings.py
- `12. A line scan is shown as a full 2D grid` --references--> `generate_raster_waveform()`  [INFERRED]
  PROBLEMS.md → app/waveforms/raster.py
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (92 total, 38 thin omitted)

### Community 1 - "test_waveform_generator_page.py"
Cohesion: 0.16
Nodes (17): connect(), enabled_kinds(), ni_device(), test_a_channel_can_send_a_scan(), test_auto_connect_finds_the_kind_that_is_there(), test_bad_wave_is_refused(), test_channels_of_the_device_are_listed(), test_debug_mode_offers_raster_and_serpentine() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 6 - "digital/conftest.py"
Cohesion: 0.06
Nodes (22): missing_requirements(), _nidaqmx_problem(), ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig (+14 more)

### Community 7 - "property_widget.py"
Cohesion: 0.13
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "test_imaging.py"
Cohesion: 0.14
Nodes (19): connect_simulated(), long_signal(), page(), small_signal(), test_axes_are_labelled_with_their_channel(), test_axis_without_a_channel_is_greyed_out(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused() (+11 more)

### Community 11 - "pytest"
Cohesion: 0.06
Nodes (15): Focus, SimulatedDaq, _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected() (+7 more)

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
Cohesion: 0.17
Nodes (7): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), test_configured_scan_loopback()

### Community 20 - "test_mydaq_analog.py"
Cohesion: 0.21
Nodes (7): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_zero()

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "test_theme_switch.py"
Cohesion: 0.13
Nodes (8): PlotWidget, Ui_SignalTab, plot_ao_outputs(), load_choice(), test_choice_is_remembered(), test_no_saved_choice_means_system(), test_switching_recolors_the_window_and_plots(), test_unknown_saved_choice_means_system()

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "MyDaq"
Cohesion: 0.05
Nodes (16): _check_ao(), _check_waveform(), DeviceLost, MyDaq, _short(), daq(), dc_sweep(), device() (+8 more)

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 26 - "TaggerSession"
Cohesion: 0.11
Nodes (3): Worker, TaggerSession, open_tagger()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "test_stop.py"
Cohesion: 0.11
Nodes (8): Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture, daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (12): _check_config(), connect(), find_mm(), load_config(), attempt(), fail(), initialize_all(), new_core() (+4 more)

### Community 30 - "StateDevice"
Cohesion: 0.18
Nodes (5): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice

### Community 31 - "test_inputs.py"
Cohesion: 0.16
Nodes (7): ai_channels(), FakeChannels, FakeTask, test_default_inputs(), test_loopback_results_name_the_inputs(), test_mioDAQ_inputs_follow_the_setting(), test_real_mioDAQ_records_on_its_inputs()

### Community 32 - "test_signal_tab.py"
Cohesion: 0.20
Nodes (8): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), test_signal_parameters_must_be_finite(), _titles()

### Community 34 - "get_scan"
Cohesion: 0.10
Nodes (11): parse_args(), show_error(), plot_beam_path(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, Micro-Manager drivers (+3 more)

### Community 36 - "test_app.py"
Cohesion: 0.06
Nodes (17): App, _role_names(), _choices(), make_window(), make(), _tabs(), test_close_shuts_the_devices_down(), test_debug_option() (+9 more)

### Community 38 - "SettingsPanel"
Cohesion: 0.08
Nodes (6): CountsPanel, TimeTaggerPage, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel, Ui_TimeTaggerPage

### Community 40 - "settings.py"
Cohesion: 0.06
Nodes (26): apply_settings(), _input_pair(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range() (+18 more)

### Community 46 - "ConnectPanel"
Cohesion: 0.16
Nodes (6): ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel

### Community 47 - "signal_tab.py"
Cohesion: 0.17
Nodes (5): closest_option(), loop_samples(), make_signal(), make_wave(), signal_options()

### Community 48 - ".write"
Cohesion: 0.16
Nodes (4): _describe(), job(), failed(), show_error()

### Community 52 - "time"
Cohesion: 0.29
Nodes (3): main(), main(), main()

### Community 55 - "PlotCanvas"
Cohesion: 0.10
Nodes (4): follow_theme(), PlotCanvas, print_colors(), swap_colors()

### Community 56 - "QWidget"
Cohesion: 0.12
Nodes (4): _block_wheel(), FloatSpinBox, IntSpinBox, _WheelBlocker

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.12
Nodes (5): core(), Shutter, test_property_widget_refuses_a_missing_property(), test_shutter_widget_opens_and_closes(), Turret

### Community 59 - "tab.py"
Cohesion: 0.21
Nodes (6): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel()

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
Cohesion: 0.21
Nodes (3): test_plot_colors_can_be_told_apart(), test_saved_image_is_dark_on_white(), test_saving_keeps_the_window_colors()

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.15
Nodes (12): connect(), page(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_counts_the_settings_channel(), test_everything_but_stop_is_greyed_while_counting(), test_live_counts() (+4 more)

### Community 65 - "numpy"
Cohesion: 0.20
Nodes (6): channel_color(), plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 67 - "LampPanel"
Cohesion: 0.36
Nodes (3): LampPanel, Ui_LampPanel, test_write_panels_disabled_while_disconnected()

### Community 68 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 69 - "test_scan_axes.py"
Cohesion: 0.14
Nodes (10): axis_channels(), from_outputs(), input_channels(), label(), _number(), to_outputs(), test_each_axis_is_read_back_on_the_input_of_its_output(), test_each_axis_takes_its_default_or_the_next_free_channel() (+2 more)

### Community 74 - "app.py"
Cohesion: 0.07
Nodes (12): apply_style(), make_palette(), make_stylesheet(), set_theme(), _windows_changed(), ThemeSwitch, colors(), save_choice() (+4 more)

### Community 76 - "_Aligner"
Cohesion: 0.07
Nodes (25): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused (+17 more)

### Community 77 - "property_widget.py"
Cohesion: 0.12
Nodes (3): LabeledSlider, StringLineEdit, _update_blocker()

### Community 79 - ".__init__"
Cohesion: 0.06
Nodes (6): DeviceCheck, DevicesTab, SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 82 - "make_application"
Cohesion: 0.07
Nodes (9): make_application(), ScopeSession, MicroscopeTab, TE2000Hub, tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors() (+1 more)

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 86 - "timetagger.py"
Cohesion: 0.20
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 87 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 91 - "mydaq.py"
Cohesion: 0.11
Nodes (5): device_kind(), find_devices(), list_devices(), open_device(), wiring()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 704 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PropertyWidget` connect `PropertyWidget` to `property_widget.py`, `DevicePropertyTable`, `create_inner_property_widget`, `QWidget`, `test_mm_widgets.py`, `tab.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `MyDaq` (e.g. with `16. The app and the hardware tests can still disturb each other` and `Loopback`) actually correct?**
  _`MyDaq` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `ShuttersWidget` connect `ShuttersWidget` to `test_mm_widgets.py`, `tab.py`, `property_widget.py`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05513784461152882 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `Outputs`, `get_scan`, `test_app.py`, `pyside6_qtwidgets`, `tab.py`, `app.py`, `SignalTab`, `.__init__`, `signal_tab.py`, `ConnectPanel`, `DevicePanel`, `imaging/page.py`, `ConnectPanel`, `PlotCanvas`, `mydaq.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._