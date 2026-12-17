# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 97 files · ~34,971 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)
- WARNING: 26 of 129 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1154 nodes · 2232 edges · 76 communities (42 shown, 34 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 129 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `0b8e537e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- TimeTaggerDevice
- DcPanel
- ConnectPanel
- test_signal_tab.py
- pytest
- test_settings.py
- TRANSFER view ("Sent vs received")
- imaging/page.py
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- device_widgets_panel.py
- .write
- TitlePage
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- SimulatedDaq
- build_ui.py
- microscope.py
- StateDevice
- app.py
- test_imaging.py
- test_mydaq_page.py
- test_style.py
- test_app.py
- loopback.py
- show_error
- Microscope
- settings.py
- Instrument
- Ui_LampPanel
- README.md
- LoopbackPanel
- _Aligner
- signal_tab.py
- ScopeSession
- apply_settings
- GridPosition
- tests/conftest.py
- d_a_sync.py
- loopback_panel.py
- DeviceCheck
- test_timetagger_page.py
- SelectorTab
- timetagger.py
- compare.py
- qtbase.py
- .write
- LiveComparison
- initialize_all
- test_microscope_tab.py
- Worker
- SimulatedTagger
- TimeTaggerPage
- Relay
- .__init__
- live_counts.py
- gui/conftest.py
- .wait
- Ui_TimeTaggerPage
- micromanager/README.md

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `make_application()` - 23 edges
4. `MyDaq` - 20 edges
5. `Instrument` - 20 edges
6. `show_error()` - 20 edges
7. `ScopePanel` - 17 edges
8. `DcPanel` - 16 edges
9. `LoopbackPanel` - 16 edges
10. `Worker` - 16 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_bad_settings_are_reported_and_not_used()` --uses--> `SettingsError`  [INFERRED]
  tests/gui/test_settings.py → app/settings.py
- `test_uncommented_template_is_valid()` --calls--> `read_settings()`  [EXTRACTED]
  tests/gui/test_settings.py → app/settings.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (76 total, 34 thin omitted)

### Community 1 - "TimeTaggerDevice"
Cohesion: 0.23
Nodes (3): _check_trigger(), TimeTaggerDevice, test_real_driver_calls()

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "ConnectPanel"
Cohesion: 0.22
Nodes (5): ConnectPanel, done(), failed(), done(), failed()

### Community 4 - "test_signal_tab.py"
Cohesion: 0.07
Nodes (14): ChannelPanel, SignalTab, Ui_ChannelPanel, closest_option(), make_signal(), signal_options(), _manual_signal_with_amplitude(), _radio() (+6 more)

### Community 6 - "pytest"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 7 - "test_settings.py"
Cohesion: 0.19
Nodes (6): template(), defaults(), test_app_requirements_match_the_full_ones(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console(), test_uncommented_template_is_valid()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "imaging/page.py"
Cohesion: 0.17
Nodes (3): ImagingPage, PlotWidget, Ui_ImagingPage

### Community 10 - "numpy"
Cohesion: 0.12
Nodes (11): plot_ao_outputs(), _analyze_sine(), test_channel_counts(), test_channels_independent(), test_configured_scan_loopback(), test_dc_accuracy(), test_gain_offset(), test_low_range() (+3 more)

### Community 11 - "ZStage"
Cohesion: 0.14
Nodes (3): Focus, PFSOffset, ZStage

### Community 12 - "Word Doc Generator"
Cohesion: 0.22
Nodes (3): add_code_block(), add_heading(), build_document()

### Community 13 - "Graphify Usage Rules"
Cohesion: 0.50
Nodes (5): graphify-out/graph.json, GRAPH_REPORT.md / wiki index, graphify query / path / explain / section, Graphify Usage Rules (CLAUDE.md), graphify update . (AST-only refresh)

### Community 15 - "tests"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, run, CANDIDATE_NAME, CANDIDATE_SHA, DEPLOY_KEY, IS_PR (+26 more)

### Community 18 - "PropertiesPanel"
Cohesion: 0.12
Nodes (4): ScopePanel, _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 19 - "ConnectPanel"
Cohesion: 0.06
Nodes (6): DevicePanel, MydaqPage, DeviceSession, Ui_DevicePanel, list_devices(), open_device()

### Community 20 - "device_widgets_panel.py"
Cohesion: 0.16
Nodes (7): DeviceWidgetsPanel, _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), Ui_DeviceWidgetsPanel

### Community 23 - "ConnectPanel"
Cohesion: 0.22
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.14
Nodes (8): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), _sweep()

### Community 25 - "set_status"
Cohesion: 0.13
Nodes (6): range_text(), set_choices(), FocusPanel, LampPanel, set_status(), Ui_FocusPanel

### Community 27 - "SimulatedDaq"
Cohesion: 0.18
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 28 - "build_ui.py"
Cohesion: 0.27
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 29 - "microscope.py"
Cohesion: 0.12
Nodes (10): _describe(), job(), _check_config(), find_mm(), load_config(), new_core(), open_microscope(), start_mm() (+2 more)

### Community 30 - "StateDevice"
Cohesion: 0.14
Nodes (4): FilterBlock, Nosepiece, OpticalPath, StateDevice

### Community 32 - "app.py"
Cohesion: 0.17
Nodes (3): DevicesTab, apply_style(), make_palette()

### Community 33 - "test_imaging.py"
Cohesion: 0.22
Nodes (10): connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output(), test_loopback_run_shows_results(), test_panels_disabled_until_connected() (+2 more)

### Community 34 - "test_mydaq_page.py"
Cohesion: 0.14
Nodes (6): make_application(), test_session_run_calls_back_on_the_gui_thread(), page(), real_page(), page(), test_no_simulated_tagger_in_normal_mode()

### Community 36 - "test_app.py"
Cohesion: 0.05
Nodes (22): App, parse_args(), _role_names(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main() (+14 more)

### Community 37 - "loopback.py"
Cohesion: 0.21
Nodes (6): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback()

### Community 38 - "show_error"
Cohesion: 0.11
Nodes (5): show_error(), CountsPanel, SettingsPanel, Ui_CountsPanel, Ui_TaggerSettingsPanel

### Community 40 - "settings.py"
Cohesion: 0.21
Nodes (7): _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), start_log()

### Community 41 - "Instrument"
Cohesion: 0.20
Nodes (6): connect(), Instrument, PerfectFocus, SerialPort, TE2000Hub, UniblitzShutter

### Community 46 - "_Aligner"
Cohesion: 0.13
Nodes (5): _Aligner, _find_start(), _valid_correlation(), main(), main()

### Community 49 - "apply_settings"
Cohesion: 0.20
Nodes (6): apply_settings(), read_settings(), SettingsError, test_bad_settings_are_reported_and_not_used(), test_first_start_writes_a_file_that_changes_nothing(), test_user_settings_replace_the_defaults()

### Community 51 - "tests/conftest.py"
Cohesion: 0.26
Nodes (6): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected()

### Community 52 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 56 - "test_timetagger_page.py"
Cohesion: 0.20
Nodes (7): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_settings_are_per_channel(), test_shutdown_while_connecting_frees_the_tagger()

### Community 57 - "SelectorTab"
Cohesion: 0.19
Nodes (3): SelectorTab, Ui_MainWindow, Ui_SelectorTab

### Community 58 - "timetagger.py"
Cohesion: 0.22
Nodes (3): _bins(), _library(), list_taggers()

### Community 59 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 63 - "initialize_all"
Cohesion: 0.67
Nodes (3): attempt(), fail(), initialize_all()

### Community 64 - "test_microscope_tab.py"
Cohesion: 0.15
Nodes (3): tab(), test_connect_failure_is_reported(), test_startup_needs_the_hub()

### Community 66 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 456 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `app.py`, `ConnectPanel`, `test_app.py`, `pyside6_qtwidgets`, `test_signal_tab.py`, `imaging/page.py`, `signal_tab.py`, `ConnectPanel`, `device_widgets_panel.py`, `ConnectPanel`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06748911465892599 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `show_error` to `Worker`, `DcPanel`, `test_signal_tab.py`, `pyside6_qtwidgets`, `test_app.py`, `LoopbackPanel`, `signal_tab.py`, `.write`, `loopback_panel.py`, `microscope.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `pyside6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.14193548387096774 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `test_microscope_tab.py`, `Worker`, `test_mydaq_page.py`, `Relay`, `.__init__`, `.wait`, `microscope.py`, `device_widgets_panel.py`, `.write`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._