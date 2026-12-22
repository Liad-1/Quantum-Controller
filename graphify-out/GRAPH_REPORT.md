# Graph Report - Quantum-Controller  (2026-12-22)

## Corpus Check
- 117 files · ~46,776 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 31 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 3)

## Summary
- 1533 nodes · 2929 edges · 95 communities (48 shown, 47 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 203 edges (avg confidence: 0.88)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `1ac2d7a5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_imaging.py
- TimeTaggerDevice
- DcPanel
- FocusPanel
- test_signal_tab.py
- digital/conftest.py
- property_widget.py
- TRANSFER view ("Sent vs received")
- LoopbackPanel
- numpy
- FakeCore
- Word Doc Generator
- Graphify Usage Rules
- .__init__
- tests
- DevicePropertyTable
- ConnectPanel
- d_a_sync.py
- Instrument
- DeviceSession
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- build
- test_stop.py
- microscope.py
- StateDevice
- SimulatedDaq
- app.py
- MyDaq
- get_scan
- test_style.py
- test_app.py
- ZStage
- SettingsPanel
- Microscope
- settings.py
- compare.py
- ShuttersWidget
- README.md
- load_config
- _sweep
- signal_tab.py
- ScopeSession
- PropertyWidget
- Worker
- TimeTaggerPage
- GridPosition
- PropertiesPanel
- show_error
- QWidget
- test_mm_widgets.py
- LiveComparison
- DeviceWidgetsPanel
- App
- steps
- updates
- properties_panel.py
- test_timetagger_page.py
- SelectorTab
- SimulatedTagger
- tests/conftest.py
- time
- live_counts.py
- tab.py
- gui/conftest.py
- loopback_panel.py
- _Aligner
- LabeledSlider
- pull_request_template.md
- TitlePage
- BoolCheckBox
- ChoiceComboBox
- _WheelBlocker
- .__init__
- create_inner_property_widget
- timetagger.py
- StringLineEdit
- ReadOnlyLabel
- ScopePanel
- TE2000Hub
- LampPanel
- mydaq.py
- DevicesTab
- test_startup_check_reports_every_device
- test_main.py

## God Nodes (most connected - your core abstractions)
1. `PropertyWidget` - 27 edges
2. `ScopeSession` - 27 edges
3. `make_application()` - 26 edges
4. `DevicePropertyTable` - 26 edges
5. `MyDaq` - 26 edges
6. `set_status()` - 25 edges
7. `LoopbackPanel` - 21 edges
8. `show_error()` - 20 edges
9. `Instrument` - 20 edges
10. `ShuttersWidget` - 19 edges

## Surprising Connections (you probably didn't know these)
- `5. Hardware calls can freeze the window` --references--> `Worker`  [INFERRED]
  PROBLEMS.md → app/gui/qtbase.py
- `Possible start-up checks` --references--> `SerialPort`  [INFERRED]
  PROBLEMS.md → app/hardware/microscope.py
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

## Communities (95 total, 47 thin omitted)

### Community 0 - "test_imaging.py"
Cohesion: 0.11
Nodes (16): ImagingPage, Ui_ImagingPage, connect_simulated(), long_signal(), page(), small_signal(), test_dc_go_to_needs_real_numbers(), test_dc_go_to_outside_grid_is_refused() (+8 more)

### Community 2 - "DcPanel"
Cohesion: 0.17
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "test_signal_tab.py"
Cohesion: 0.06
Nodes (16): ChannelPanel, PlotCanvas, PlotWidget, print_colors(), SignalTab, Ui_ChannelPanel, Ui_SignalTab, _manual_signal_with_amplitude() (+8 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.06
Nodes (22): missing_requirements(), _nidaqmx_problem(), ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig (+14 more)

### Community 7 - "property_widget.py"
Cohesion: 0.12
Nodes (3): device_icon(), icon(), test_every_icon_file_draws()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 10 - "numpy"
Cohesion: 0.16
Nodes (10): _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range(), test_noise() (+2 more)

### Community 11 - "FakeCore"
Cohesion: 0.17
Nodes (5): Focus, FakeCore, test_bad_moves_are_refused(), test_move_by_starts_from_the_real_position(), test_move_by_stays_within_the_safety_limit()

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (35): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+27 more)

### Community 19 - "ConnectPanel"
Cohesion: 0.16
Nodes (6): ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel

### Community 20 - "d_a_sync.py"
Cohesion: 0.20
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 21 - "Instrument"
Cohesion: 0.12
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "DeviceSession"
Cohesion: 0.06
Nodes (6): DevicePanel, MydaqPage, DeviceSession, 7. A lost Time Tagger still shows as connected, page(), real_page()

### Community 23 - "ConnectPanel"
Cohesion: 0.23
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.15
Nodes (7): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results()

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 26 - "TaggerSession"
Cohesion: 0.11
Nodes (3): Relay, TaggerSession, open_tagger()

### Community 27 - "build"
Cohesion: 0.07
Nodes (29): defaults, if, name, runs-on, steps, timeout-minutes, concurrency, cancel-in-progress (+21 more)

### Community 28 - "test_stop.py"
Cohesion: 0.18
Nodes (3): daq(), FakeTask, test_stop_ends_the_output_then_zeroes_it()

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "StateDevice"
Cohesion: 0.15
Nodes (6): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 31 - "SimulatedDaq"
Cohesion: 0.15
Nodes (6): _check_ao(), _check_waveform(), SimulatedDaq, test_bad_dc_is_refused(), test_one_bad_sample_refuses_the_waveform(), test_the_limit_itself_is_allowed()

### Community 34 - "get_scan"
Cohesion: 0.19
Nodes (7): check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main(), test_each_axis_stays_on_its_own_output(), test_unknown_direction_is_refused()

### Community 36 - "test_app.py"
Cohesion: 0.11
Nodes (11): parse_args(), _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration(), test_debug_option(), test_scan_config_starts_blank_with_the_title(), test_scan_requirements_name_real_scans_and_devices() (+3 more)

### Community 40 - "settings.py"
Cohesion: 0.07
Nodes (25): apply_settings(), _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), read_settings() (+17 more)

### Community 41 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 45 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 47 - "signal_tab.py"
Cohesion: 0.12
Nodes (5): plot_ao_outputs(), closest_option(), make_signal(), signal_options(), Micro-Manager drivers

### Community 48 - "ScopeSession"
Cohesion: 0.06
Nodes (12): make_application(), ScopeSession, failed(), show_error(), tab(), test_connect_failure_is_reported(), test_jog_is_relative(), test_session_run_calls_back_on_the_gui_thread() (+4 more)

### Community 52 - "TimeTaggerPage"
Cohesion: 0.16
Nodes (5): TimeTaggerPage, Ui_TimeTaggerPage, page(), test_no_simulated_tagger_in_normal_mode(), test_shutdown_while_connecting_frees_the_tagger()

### Community 54 - "PropertiesPanel"
Cohesion: 0.21
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 55 - "show_error"
Cohesion: 0.18
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 56 - "QWidget"
Cohesion: 0.15
Nodes (3): _block_wheel(), FloatSpinBox, IntSpinBox

### Community 57 - "test_mm_widgets.py"
Cohesion: 0.13
Nodes (4): core(), Shutter, test_property_widget_refuses_a_missing_property(), Turret

### Community 60 - "App"
Cohesion: 0.18
Nodes (5): App, _role_names(), make_window(), make(), two_roles()

### Community 61 - "steps"
Cohesion: 0.12
Nodes (15): description, MODULES, inputs, modules, default, description, required, name (+7 more)

### Community 62 - "updates"
Cohesion: 0.17
Nodes (11): patterns, prefix, actions, interval, updates, commit-message, directory, groups (+3 more)

### Community 64 - "test_timetagger_page.py"
Cohesion: 0.26
Nodes (7): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_missing_library_is_explained(), test_settings_are_per_channel()

### Community 66 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 67 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 71 - "tab.py"
Cohesion: 0.17
Nodes (7): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), MicroscopeTab, Ui_MicroscopeTab

### Community 75 - "loopback_panel.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 76 - "_Aligner"
Cohesion: 0.07
Nodes (25): _Aligner, _find_start(), _valid_correlation(), 10. No automated test covers the real microscope, 11. Scan settings are not checked when running from source, 12. A line scan is shown as a full 2D grid, 13. The µm scale fits only one objective, 14. `nan` as the time window is not refused (+17 more)

### Community 84 - "create_inner_property_widget"
Cohesion: 0.16
Nodes (3): create_inner_property_widget(), _get_allowed_values(), PPropValueWidget

### Community 85 - "timetagger.py"
Cohesion: 0.22
Nodes (4): _bins(), _check_trigger(), _library(), list_taggers()

### Community 89 - "TE2000Hub"
Cohesion: 0.25
Nodes (5): Stopped, 1. Package overview, 2. Module dependencies, 3. Build, test and release, Quantum Controller — architecture

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 638 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **47 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ScopeSession` connect `ScopeSession` to `TaggerSession`, `Worker`, `microscope.py`, `tab.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_imaging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11182795698924732 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `app.py`, `test_imaging.py`, `test_signal_tab.py`, `tab.py`, `mydaq.py`, `DevicesTab`, `signal_tab.py`, `qtbase.py`, `ConnectPanel`, `DeviceSession`, `ConnectPanel`, `DeviceWidgetsPanel`, `App`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05868118572292801 - nodes in this community are weakly interconnected._
- **Why does `PropertyWidget` connect `PropertyWidget` to `property_widget.py`, `tab.py`, `DevicePropertyTable`, `create_inner_property_widget`, `QWidget`, `test_mm_widgets.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `digital/conftest.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05649350649350649 - nodes in this community are weakly interconnected._