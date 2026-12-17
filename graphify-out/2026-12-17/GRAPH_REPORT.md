# Graph Report - Quantum-Controller  (2026-12-17)

## Corpus Check
- 90 files · ~30,498 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: .ui 17, .pyi 4, (none) 1)
- WARNING: 23 of 115 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1034 nodes · 2026 edges · 60 communities (36 shown, 24 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 126 edges (avg confidence: 0.87)
- Token cost: 52,106 input · 0 output

## Graph Freshness
- Built from commit: `28e174fc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MyDaq
- device_widgets_panel.py
- DcPanel
- SimulatedTagger
- test_signal_tab.py
- digital/conftest.py
- FocusPanel
- compare.py
- show_error
- build_ui.py
- ZStage
- Word Doc Generator
- Graphify Usage Rules
- tests
- PropertiesPanel
- ConnectPanel
- tab.py
- Instrument
- TimeTaggerPage
- ConnectPanel
- mydaq.py
- test_imaging.py
- TaggerSession
- numpy
- set_status
- microscope.py
- instruments.py
- ScopePanel
- loopback.py
- SettingsPanel
- signal_tab.py
- test_app.py
- Worker
- Microscope
- next_chunk
- LampPanel
- live_counts.py
- README.md
- LoopbackPanel
- _Aligner
- ScopeSession
- gui/conftest.py
- Relay
- DevicePanel
- load_config
- app.py
- TimeTaggerDevice
- test_timetagger_page.py
- measure_offset
- timetagger.py
- TitlePage

## God Nodes (most connected - your core abstractions)
1. `ScopeSession` - 27 edges
2. `set_status()` - 21 edges
3. `MyDaq` - 20 edges
4. `Instrument` - 20 edges
5. `make_application()` - 20 edges
6. `show_error()` - 20 edges
7. `ScopePanel` - 17 edges
8. `LoopbackPanel` - 16 edges
9. `DcPanel` - 16 edges
10. `Worker` - 16 edges

## Surprising Connections (you probably didn't know these)
- `LiveComparison view support` --references--> `LiveComparison`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `plot_comparison view parameter (replaces remove_fit)` --references--> `plot_comparison()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/compare.py
- `test_debug_option()` --calls--> `parse_args()`  [EXTRACTED]
  tests/gui/test_app.py → app/gui/app.py
- `_setup_axes(fig, rate, k, view)` --references--> `plot_beam_path()`  [EXTRACTED]
  docs/plan_sent_vs_received_view.md → app/plotting/beam_path.py
- `page()` --calls--> `make_application()`  [EXTRACTED]
  tests/gui/test_imaging.py → app/gui/app.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **compare.py view-switch changes** — docs_plan_sent_vs_received_view_views, docs_plan_sent_vs_received_view_setup_axes, docs_plan_sent_vs_received_view_setup_transfer, docs_plan_sent_vs_received_view_livecomparison_change, docs_plan_sent_vs_received_view_plot_comparison_change [EXTRACTED 1.00]

## Communities (60 total, 24 thin omitted)

### Community 0 - "MyDaq"
Cohesion: 0.05
Nodes (17): _check_ao(), _check_waveform(), MyDaq, SimulatedDaq, daq(), dc_sweep(), device(), loop() (+9 more)

### Community 2 - "DcPanel"
Cohesion: 0.19
Nodes (3): DcPanel, _range_text(), Ui_DcPanel

### Community 3 - "SimulatedTagger"
Cohesion: 0.24
Nodes (3): SimulatedTagger, test_auto_connect_opens_a_found_tagger_only(), fake_open()

### Community 4 - "test_signal_tab.py"
Cohesion: 0.07
Nodes (14): ChannelPanel, SignalTab, Ui_ChannelPanel, closest_option(), make_signal(), signal_options(), _manual_signal_with_amplitude(), _radio() (+6 more)

### Community 6 - "digital/conftest.py"
Cohesion: 0.08
Nodes (16): ao_source(), AOSource, device(), di_all(), falling_thresholds(), InputRig, pytest_terminal_summary(), rig() (+8 more)

### Community 8 - "compare.py"
Cohesion: 0.05
Nodes (22): plot_beam_path(), GridPosition, LiveComparison, plot_comparison(), _setup_time(), _setup_transfer(), _short(), _transfer_title() (+14 more)

### Community 9 - "show_error"
Cohesion: 0.22
Nodes (3): show_error(), CountsPanel, Ui_CountsPanel

### Community 10 - "build_ui.py"
Cohesion: 0.09
Nodes (12): _hardware_folder(), pytest_configure(), pytest_ignore_collect(), pytest_report_header(), pytest_sessionfinish(), _selected(), build(), compile_ui() (+4 more)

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

### Community 19 - "ConnectPanel"
Cohesion: 0.19
Nodes (6): ConnectPanel, done(), failed(), done(), failed(), Ui_DevicePanel

### Community 20 - "tab.py"
Cohesion: 0.21
Nodes (6): _property_widget(), factory(), shutter_panel(), _shutter_widget(), turrets_panel(), Ui_MicroscopeTab

### Community 21 - "Instrument"
Cohesion: 0.13
Nodes (4): Instrument, Lamp, PerfectFocus, UniblitzShutter

### Community 22 - "TimeTaggerPage"
Cohesion: 0.16
Nodes (4): TimeTaggerPage, Ui_TimeTaggerPage, page(), test_shutdown_while_connecting_frees_the_tagger()

### Community 23 - "ConnectPanel"
Cohesion: 0.25
Nodes (4): ConnectPanel, done(), failed(), Ui_ConnectPanel

### Community 24 - "mydaq.py"
Cohesion: 0.19
Nodes (3): list_devices(), main(), main()

### Community 25 - "test_imaging.py"
Cohesion: 0.22
Nodes (10): connect_simulated(), page(), small_signal(), test_dc_go_to_outside_grid_is_refused(), test_dc_step_go_to_and_zero(), test_grid_follows_dc_output(), test_loopback_run_shows_results(), test_panels_disabled_until_connected() (+2 more)

### Community 27 - "numpy"
Cohesion: 0.22
Nodes (6): plot_ao_outputs(), test_channel_counts(), test_channels_independent(), test_dc_accuracy(), test_gain_offset(), test_low_range()

### Community 28 - "set_status"
Cohesion: 0.25
Nodes (3): range_text(), set_choices(), set_status()

### Community 29 - "microscope.py"
Cohesion: 0.13
Nodes (8): _describe(), job(), _check_config(), find_mm(), new_core(), open_microscope(), start_mm(), main()

### Community 30 - "instruments.py"
Cohesion: 0.13
Nodes (7): connect(), FilterBlock, Nosepiece, OpticalPath, SerialPort, StateDevice, TE2000Hub

### Community 34 - "loopback.py"
Cohesion: 0.17
Nodes (7): analyze(), ChannelResult, clarity_word(), format_table(), LoopbackResult, run_loopback(), test_configured_scan_loopback()

### Community 37 - "test_app.py"
Cohesion: 0.21
Nodes (8): _choices(), _tabs(), test_close_shuts_the_devices_down(), test_debug_adds_signal_configuration(), test_debug_option(), test_scan_config_starts_blank_with_the_title(), test_select_box_switches_instrument(), test_two_tabs_by_default()

### Community 40 - "next_chunk"
Cohesion: 0.29
Nodes (4): next_chunk(), square(), user_ao0(), user_ao1()

### Community 45 - "LoopbackPanel"
Cohesion: 0.08
Nodes (5): LoopbackPanel, _timer(), ImagingPage, Ui_ImagingPage, Ui_LoopbackPanel

### Community 46 - "_Aligner"
Cohesion: 0.22
Nodes (3): _Aligner, _find_start(), _valid_correlation()

### Community 48 - "ScopeSession"
Cohesion: 0.06
Nodes (12): make_application(), ScopeSession, failed(), show_error(), MicroscopeTab, make_window(), make(), tab() (+4 more)

### Community 51 - "DevicePanel"
Cohesion: 0.07
Nodes (5): DevicePanel, MydaqPage, DeviceSession, open_device(), page()

### Community 53 - "load_config"
Cohesion: 0.36
Nodes (5): load_config(), attempt(), fail(), initialize_all(), _try()

### Community 54 - "app.py"
Cohesion: 0.13
Nodes (7): App, parse_args(), check_scan_fits(), generate_raster_waveform(), get_scan(), ScanConfigError, main()

### Community 55 - "TimeTaggerDevice"
Cohesion: 0.23
Nodes (3): _check_trigger(), TimeTaggerDevice, test_real_driver_calls()

### Community 56 - "test_timetagger_page.py"
Cohesion: 0.22
Nodes (6): connect(), test_bad_count_settings_are_refused(), test_connect_and_disconnect(), test_count_error_is_shown_once(), test_live_counts(), test_settings_are_per_channel()

### Community 58 - "timetagger.py"
Cohesion: 0.22
Nodes (3): _bins(), _library(), list_taggers()

### Community 61 - "TitlePage"
Cohesion: 0.11
Nodes (4): SelectorTab, TitlePage, Ui_MainWindow, Ui_SelectorTab

## Knowledge Gaps
- **4 isolated node(s):** `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line`, `Plan: Sent vs Received View`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 403 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `set_status()` connect `set_status` to `qtbase.py`, `device_widgets_panel.py`, `signal_tab.py`, `pyside6_qtwidgets`, `test_signal_tab.py`, `LoopbackPanel`, `timetagger/page.py`, `DevicePanel`, `tab.py`, `ConnectPanel`, `ConnectPanel`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ScopeSession` (e.g. with `Relay` and `Worker`) actually correct?**
  _`ScopeSession` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `GRAPH_REPORT.md / wiki index`, `graphify query / path / explain / section`, `Ideal y = x Reference Line` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MyDaq` be split into smaller, more focused modules?**
  _Cohesion score 0.052884615384615384 - nodes in this community are weakly interconnected._
- **Why does `ScopeSession` connect `ScopeSession` to `Relay`, `tab.py`, `microscope.py`, `Worker`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `test_signal_tab.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06938775510204082 - nodes in this community are weakly interconnected._
- **Why does `show_error()` connect `show_error` to `qtbase.py`, `DcPanel`, `SettingsPanel`, `signal_tab.py`, `test_signal_tab.py`, `LoopbackPanel`, `timetagger/page.py`, `ScopeSession`, `app.py`, `microscope.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._