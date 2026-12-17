# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 97 files · ~34,976 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 26 file(s) not represented in the graph (top: .ui 17, .pyi 4, .dll 2)
- WARNING: 26 of 129 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1155 nodes · 2232 edges · 71 communities (36 shown, 35 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.86)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `0b8e537e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- test_timetagger_page.py
- DcPanel
- FocusPanel
- channel_panel.py
- pyside6_qtcore
- pytest
- test_settings.py
- TRANSFER view ("Sent vs received")
- loopback_panel.py
- numpy
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- tab.py
- Instrument
- DeviceSession
- ConnectPanel
- analog/conftest.py
- set_status
- TaggerSession
- SimulatedDaq
- build_ui.py
- microscope.py
- instruments.py
- app.py
- test_imaging.py
- test_mydaq_page.py
- test_style.py
- test_app.py
- ChannelPanel
- show_error
- Microscope
- settings.py
- SignalTab
- Ui_LampPanel
- README.md
- test_signal_tab.py
- _Aligner
- signal_tab.py
- ScopeSession
- apply_settings
- GridPosition
- pyside6_qtgui
- d_a_sync.py
- show_error
- sine_ao0.py
- ScopePanel
- PlotWidget
- compare.py
- qtbase.py
- .write
- LiveComparison
- load_config
- test_microscope_tab.py
- DeviceWidgetsPanel
- test_startup_needs_the_hub
- TimeTaggerPage
- MicroscopeTab
- live_counts.py
- micromanager/README.md

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 26 edges
2. `set_status()` - 25 edges
3. `make_application()` - 23 edges
4. `Instrument` - 20 edges
5. `MyDaq` - 20 edges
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
- `test_no_simulated_tagger_in_normal_mode()` --calls--> `make_application()`  [EXTRACTED]
  tests/gui/test_timetagger_page.py → app/gui/app.py
- `_sweep()` --references--> `MyDaq`  [EXTRACTED]
  tests/hardware/analog/conftest.py → app/hardware/mydaq.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (71 total, 35 thin omitted)

### Community 1 - "test_timetagger_page.py"
Cohesion: 0.06
Nodes (18): _bins(), _check_trigger(), _library(), list_taggers(), SimulatedTagger, TimeTaggerDevice, connect(), page() (+10 more)

### Community 2 - "DcPanel"
Cohesion: 0.16
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 4 - "channel_panel.py"
Cohesion: 0.21
Nodes (3): Ui_ChannelPanel, closest_option(), make_signal()

### Community 6 - "pytest"
Cohesion: 0.05
Nodes (23): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), errors(), ao_source() (+15 more)

### Community 7 - "test_settings.py"
Cohesion: 0.19
Nodes (6): template(), defaults(), test_app_requirements_match_the_full_ones(), test_installed_copy_reads_its_settings(), test_log_catches_errors_without_a_console(), test_uncommented_template_is_valid()

### Community 8 - "TRANSFER view ("Sent vs received")"
Cohesion: 0.18
Nodes (14): Difference Graph (removed), Ideal y = x Reference Line, LiveComparison view support, LoopbackResult / ChannelResult (unchanged), Plan: Sent vs Received View, plot_comparison view parameter (replaces remove_fit), _setup_axes(fig, rate, k, view), _setup_transfer(ax, ch, sent, labels) (+6 more)

### Community 9 - "loopback_panel.py"
Cohesion: 0.06
Nodes (7): LoopbackPanel, _timer(), ImagingPage, Worker, Ui_ImagingPage, Ui_LoopbackPanel, format_table()

### Community 10 - "numpy"
Cohesion: 0.12
Nodes (14): analyze(), ChannelResult, clarity_word(), LoopbackResult, run_loopback(), _analyze_sine(), test_channel_counts(), test_channels_independent() (+6 more)

### Community 11 - "ZStage"
Cohesion: 0.17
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
Cohesion: 0.18
Nodes (3): _apply_theme(), PropertiesPanel, Ui_PropertiesPanel

### Community 19 - "ConnectPanel"
Cohesion: 0.06
Nodes (9): DevicePanel, MydaqPage, ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel (+1 more)

### Community 20 - "tab.py"
Cohesion: 0.18
Nodes (6): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), Ui_MicroscopeTab

### Community 21 - "Instrument"
Cohesion: 0.09
Nodes (5): Instrument, Lamp, PerfectFocus, TE2000Hub, UniblitzShutter

### Community 23 - "ConnectPanel"
Cohesion: 0.18
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "analog/conftest.py"
Cohesion: 0.12
Nodes (9): dc_sweep(), device(), loop(), Loopback, low_range_sweep(), pytest_terminal_summary(), results(), _sweep() (+1 more)

### Community 25 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 26 - "TaggerSession"
Cohesion: 0.11
Nodes (3): Relay, TaggerSession, open_tagger()

### Community 27 - "SimulatedDaq"
Cohesion: 0.19
Nodes (3): _check_ao(), _check_waveform(), SimulatedDaq

### Community 28 - "build_ui.py"
Cohesion: 0.27
Nodes (6): build(), compile_ui(), find_uic(), main(), stale_files(), target()

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (9): _describe(), job(), _check_config(), connect(), find_mm(), new_core(), open_microscope(), start_mm() (+1 more)

### Community 30 - "instruments.py"
Cohesion: 0.18
Nodes (5): FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice

### Community 32 - "app.py"
Cohesion: 0.05
Nodes (8): DeviceCheck, DevicesTab, SelectorTab, apply_style(), make_palette(), TitlePage, Ui_MainWindow, Ui_SelectorTab

### Community 33 - "test_imaging.py"
Cohesion: 0.23
Nodes (10): connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output(), test_loopback_run_shows_results(), test_panels_disabled_until_connected() (+2 more)

### Community 36 - "test_app.py"
Cohesion: 0.05
Nodes (22): App, parse_args(), _role_names(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main() (+14 more)

### Community 40 - "settings.py"
Cohesion: 0.21
Nodes (7): _not_negative(), _number(), _pair(), _positive(), _positive_pair(), _range(), start_log()

### Community 45 - "test_signal_tab.py"
Cohesion: 0.23
Nodes (7): _manual_signal_with_amplitude(), _radio(), tab(), test_beam_path_test_redraws_and_disables_time_window(), test_invalid_number_shows_error_on_enter(), test_over_limit_signal_shows_red_warning(), _titles()

### Community 46 - "_Aligner"
Cohesion: 0.16
Nodes (4): _Aligner, _find_start(), open_device(), _valid_correlation()

### Community 47 - "signal_tab.py"
Cohesion: 0.18
Nodes (3): plot_ao_outputs(), plot_beam_path(), signal_options()

### Community 49 - "apply_settings"
Cohesion: 0.20
Nodes (6): apply_settings(), read_settings(), SettingsError, test_bad_settings_are_reported_and_not_used(), test_first_start_writes_a_file_that_changes_nothing(), test_user_settings_replace_the_defaults()

### Community 52 - "d_a_sync.py"
Cohesion: 0.22
Nodes (6): measure_offset(), next_chunk(), rising(), square(), user_ao0(), user_ao1()

### Community 59 - "compare.py"
Cohesion: 0.21
Nodes (5): plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title()

### Community 63 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 64 - "test_microscope_tab.py"
Cohesion: 0.19
Nodes (5): make_application(), tab(), test_connect_failure_is_reported(), test_session_run_calls_back_on_the_gui_thread(), test_session_run_reports_errors()

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 457 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `show_error()` connect `show_error` to `DcPanel`, `test_app.py`, `pyside6_qtcore`, `show_error`, `loopback_panel.py`, `SignalTab`, `signal_tab.py`, `microscope.py`, `qtbase.py`, `.write`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_timetagger_page.py` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `set_status()` connect `set_status` to `app.py`, `DeviceWidgetsPanel`, `test_app.py`, `loopback_panel.py`, `SignalTab`, `signal_tab.py`, `ConnectPanel`, `tab.py`, `ConnectPanel`, `qtbase.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.053185271770894216 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `test_microscope_tab.py`, `MicroscopeTab`, `loopback_panel.py`, `microscope.py`, `tab.py`, `.run`, `TaggerSession`, `.write`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._