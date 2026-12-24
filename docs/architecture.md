# Quantum Controller — architecture

Diagrams generated from the actual `import` statements in `main.py` and `app/`.

## 1. Package overview

Only the libraries tied to the lab hardware are drawn. The general ones
(PySide6, matplotlib, numpy) are left out.

```mermaid
flowchart TD
    main["main.py<br/>entry point"]

    run["app/app.py<br/>Application: the whole run"]
    core["app/ shared<br/>settings.py · config.py · theme.py"]
    gui["app/gui<br/>PySide6 main window, pages, panels"]
    waveforms["app/waveforms<br/>raster scans, signal shapes"]
    plotting["app/plotting<br/>matplotlib figures"]
    hardware["app/hardware<br/>instrument drivers"]

    subgraph ext["External SDKs and devices"]
        nidaqmx["nidaqmx<br/>NI myDAQ / mioDAQ"]
        swabian["Swabian.TimeTagger"]
        pymm["pymmcore / pymmcore-plus<br/>Micro-Manager"]
        drivers["drivers/micromanager<br/>LabMicroScope.cfg +<br/>device adapter DLLs<br/>(TE2000 COM4, shutter COM5,<br/>pE-4000 USB serial)"]
    end

    userdata[("user data folder (LOCALAPPDATA)<br/>settings.toml · log.txt · theme.txt")]

    main --> run
    run --> gui
    run --> waveforms
    run --> hardware
    run --> core

    gui --> waveforms
    gui --> plotting
    gui --> hardware
    waveforms --> hardware

    gui --> core
    waveforms --> core
    plotting --> core
    hardware --> core

    hardware --> nidaqmx
    hardware --> swabian
    hardware --> pymm
    gui -- "mm_widgets" --> pymm
    pymm --> drivers
    core -. "MM_PATH / MM_CONFIG" .-> drivers
    core -. "settings.toml, log.txt:<br/>installed copy only" .-> userdata
    core -. "theme.txt: theme switch" .-> userdata
```

## 2. Module dependencies

Solid arrow: real use (classes, functions). Dotted arrow: only constants,
exceptions or types (`SIMULATED`, `AO_LIMIT_V`, `Stopped`, `TE2000Hub`, ...).

Left out to keep it readable, because nearly every module imports them:
`app/config.py`, `app/settings.py`, `app/theme.py`, `app/gui/qtbase.py`
(Worker, Relay, show_error, set_status), `app/gui/style.py` and the generated
`app/gui/ui/ui_*.py` forms. The general libraries PySide6, matplotlib and
numpy are left out too.

```mermaid
flowchart LR
    main["main.py"]
    run["app/app.py<br/>Application"]

    subgraph gui["app/gui"]
        startup["startup.py<br/>options, Qt application"]
        mainwin["main_window.py<br/>MainWindow"]
        loadscr["loading_screen.py<br/>LoadingScreen"]
        loader["auto_loader.py<br/>AutoLoader"]
        App["app.py<br/>App window"]
        title["title_page.py"]
        selector["selector_tab.py"]
        themesw["theme_switch.py"]
        devcheck["device_check.py<br/>DevicesTab"]
        sigtab["signal_tab.py"]
        channel["channel_panel.py"]

        subgraph g_mydaq["mydaq/"]
            md_page["page.py<br/>WaveformGeneratorPage"]
            md_dev["device_panel.py"]
            md_out["outputs.py"]
            md_sess["session.py<br/>DeviceSession"]
        end

        subgraph g_img["imaging/"]
            im_page["page.py<br/>ImagingPage"]
            im_dc["dc_panel.py"]
            im_loop["loopback_panel.py"]
        end

        subgraph g_tt["timetagger/"]
            tt_page["page.py<br/>TimeTaggerPage"]
            tt_conn["connect_panel.py"]
            tt_counts["counts_panel.py"]
            tt_set["settings_panel.py"]
            tt_sess["session.py<br/>TaggerSession"]
        end

        subgraph g_sc["microscope/"]
            sc_tab["tab.py<br/>MicroscopeTab"]
            sc_conn["connect_panel.py"]
            sc_focus["focus_panel.py"]
            sc_lamp["lamp_panel.py"]
            sc_shut["shutter_panel.py"]
            sc_props["properties_panel.py"]
            sc_wid["device_widgets_panel.py"]
            sc_mmw["mm_widgets/<br/>copied from pymmcore-widgets"]
            sc_base["base.py<br/>ScopePanel"]
            sc_sess["session.py<br/>ScopeSession"]
        end

        subgraph g_cl["coolled/"]
            cl_page["page.py<br/>CoolLEDPage"]
            cl_conn["connect_panel.py"]
            cl_unit["unit_panel.py"]
            cl_all["all_panel.py"]
            cl_out["outputs_panel.py"]
            cl_chan["channel_panel.py"]
            cl_base["base.py<br/>LightPanel"]
            cl_sess["session.py<br/>LightSession"]
        end
    end

    subgraph wf["app/waveforms"]
        raster["raster.py<br/>get_scan"]
        signals["signals.py"]
    end

    subgraph pl["app/plotting"]
        ao["ao_outputs.py"]
        beam["beam_path.py"]
        compare["compare.py"]
    end

    subgraph hw["app/hardware"]
        h_mydaq["mydaq.py"]
        h_axes["scan_axes.py<br/>X / Y channels"]
        h_loop["loopback.py"]
        h_ports["ports.py<br/>COM / USB port list"]
        h_tt["timetagger.py"]
        h_scope["microscope.py"]
        h_cl["coolled.py<br/>pE-4000"]
    end

    nidaqmx[("nidaqmx")]
    swabian[("Swabian.TimeTagger")]
    pymm[("pymmcore / pymmcore-plus")]

    %% entry point
    main --> run
    run --> startup
    run --> mainwin
    run --> App
    run --> raster
    run --> h_mydaq

    %% main window tabs
    App --> title
    App --> selector
    App --> themesw
    App --> devcheck
    App --> loader
    App --> sigtab
    App --> md_page
    App --> md_sess
    App --> im_page
    App --> tt_page
    App --> sc_tab
    App --> cl_page
    App -.-> h_mydaq

    %% start-up: scan the ports, connect what is supported
    mainwin --> loadscr
    mainwin -.-> title
    loadscr --> title
    loader -.-> loadscr
    loader --> h_ports
    loader -.-> h_mydaq
    loader -.-> h_scope
    loader -.-> h_cl

    %% scan config / signal tab
    sigtab --> channel
    sigtab --> raster
    sigtab --> signals
    sigtab --> ao
    sigtab --> beam
    sigtab -.-> h_mydaq
    channel --> signals

    %% waveform generator (myDAQ / mioDAQ)
    md_page --> md_dev
    md_page --> md_out
    md_page -.-> h_mydaq
    md_out --> channel
    md_out --> raster
    md_out --> signals
    md_dev --> h_mydaq
    md_sess --> h_mydaq

    %% imaging
    im_page --> im_dc
    im_page --> im_loop
    im_page -.-> h_mydaq
    im_dc --> raster
    im_dc --> h_axes
    im_loop --> raster
    im_loop --> compare
    im_loop --> h_loop
    im_loop --> h_mydaq
    im_loop --> h_axes

    %% time tagger
    tt_page --> tt_conn
    tt_page --> tt_counts
    tt_page --> tt_set
    tt_page --> tt_sess
    tt_conn -.-> h_tt
    tt_sess --> h_tt

    %% microscope
    sc_tab --> sc_conn
    sc_tab --> sc_focus
    sc_tab --> sc_lamp
    sc_tab --> sc_shut
    sc_tab --> sc_props
    sc_tab --> sc_wid
    sc_tab --> sc_sess
    sc_tab -.-> h_scope
    sc_focus --> sc_base
    sc_lamp --> sc_base
    sc_shut --> sc_base
    sc_props --> sc_base
    sc_wid --> sc_base
    sc_base --> sc_sess
    sc_lamp -.-> h_scope
    sc_shut -.-> h_scope
    sc_sess --> h_scope

    %% light source (CoolLED pE-4000)
    cl_page --> cl_conn
    cl_page --> cl_unit
    cl_page --> cl_all
    cl_page --> cl_out
    cl_page --> cl_chan
    cl_page --> cl_sess
    cl_page -.-> h_cl
    cl_unit --> cl_base
    cl_all --> cl_base
    cl_out --> cl_base
    cl_chan --> cl_base
    cl_conn -.-> h_cl
    cl_out -.-> h_cl
    cl_chan -.-> h_cl
    cl_sess --> h_cl
    h_cl --> h_scope

    %% waveforms -> hardware
    raster -.-> h_mydaq

    %% hardware -> SDKs
    h_mydaq --> nidaqmx
    h_tt --> swabian
    h_scope --> pymm
    h_cl --> pymm

    %% microscope GUI -> its copied widgets (bypass app/hardware,
    %% built on the session's core after a connect)
    sc_wid --> sc_mmw
    sc_props --> sc_mmw
    sc_mmw --> pymm
```

## 3. Build, test and release

```mermaid
flowchart LR
    ui_src["app/gui/ui/*.ui<br/>edited in Qt Designer"]
    ui_py["app/gui/ui/ui_*.py<br/>generated, never edited"]
    ui_src -->|"tools/build_ui.py<br/>pyside6-uic"| ui_py

    branch["feature branch"]
    prepush["tools/pre_push.ps1<br/>git pre-push hook:<br/>pytest without hardware"]
    dependabot["Dependabot<br/>monthly PR updating<br/>GitHub Actions versions"]
    gate["tests.yml on lab PC<br/>waits for owner approval,<br/>merge with master,<br/>pytest --hardware analog<br/>in the lab PC's venv (CI_PYTHON)"]
    flag["flag-github-changes.yml<br/>GitHub-hosted: fails a PR<br/>changing .github/<br/>not made by the owner"]
    hook["tools/lab_pc_job_hook.ps1<br/>copy on the lab PC runs<br/>before every job: refuses<br/>jobs not from master<br/>or owner-approved"]
    master["master"]
    build["build-exe.yml on lab PC<br/>PyInstaller with<br/>tools/QuantumController.spec,<br/>in the lab PC's venv (CI_PYTHON)"]
    install["lab PC install<br/>ProgramData folder +<br/>Public desktop shortcut"]
    local["tools/build_app.cmd<br/>local build of the working tree"]
    local_install["this PC's install<br/>LOCALAPPDATA folder +<br/>your desktop shortcut"]

    branch -->|"git push"| prepush
    prepush -->|"PR into master<br/>or push to-master/*<br/>(owner only)"| gate
    prepush -->|"PR into master"| flag
    flag -->|"warns before<br/>owner approves"| gate
    gate -->|"all tests pass:<br/>push tested commit,<br/>delete to-master/* or<br/>Dependabot branch"| master
    dependabot --> gate
    dependabot -->|"always flagged"| flag
    master --> build
    hook -->|"checks each job"| gate
    hook -->|"checks each job"| build
    build --> install
    local --> local_install
```
