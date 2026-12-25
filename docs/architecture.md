# Quantum Controller — architecture

Diagrams generated from the actual `import` statements in `main.py` and `app/`.

## 1. Package overview

Only the libraries tied to the lab hardware are drawn. The general ones
(PySide6, matplotlib, numpy) are left out.

```mermaid
flowchart TD

    subgraph ext["External SDKs and devices"]
        drivers["drivers/micromanager<br/>LabMicroScope.cfg +<br/>device adapter DLLs<br/>(TE2000 COM4, shutter COM5,<br/>pE-4000 USB serial)"]
        pymm["pymmcore / pymmcore-plus<br/>Micro-Manager"]
        swabian["Swabian.TimeTagger"]
        nidaqmx["nidaqmx<br/>NI myDAQ / mioDAQ"]
    end
    gui["app/gui<br/>PySide6 main window, pages, panels"]
    userdata[("user data folder (LOCALAPPDATA)<br/>settings.toml · log.txt")]
    plotting["app/plotting<br/>matplotlib figures"]
    core["app/ shared<br/>settings.py · config.py · theme.py"]
    main["main.py<br/>entry point"]
    hardware["app/hardware<br/>instrument drivers"]
    run["app/app.py<br/>Application: the whole run"]
    waveforms["app/waveforms<br/>raster scans, signal shapes"]

    waveforms --> hardware
    gui --> waveforms
    gui --> plotting
    gui --> hardware

    run --> gui
    main --> run
    run --> core

    hardware --> nidaqmx
    hardware --> swabian
    core -. "settings.toml, log.txt:<br/>installed copy only" .-> userdata
    core -. "MM_PATH / MM_CONFIG" .-> drivers
    hardware --> pymm
    core -. "THEME, SCAN_SIZE, STEP_SIZE<br/>in settings.toml: set in the app" .-> userdata
    pymm --> drivers
    gui -- "mm_widgets" --> pymm

    gui --> core
    plotting --> core
    waveforms --> core
    hardware --> core
```

## 2. Module dependencies

Solid arrow: real use (classes, functions). Dotted arrow: only constants,
exceptions or types (`SIMULATED`, `AO_LIMIT_V`, `Stopped`, `TE2000Hub`, ...).

Left out to keep it readable, because nearly every module imports them:
`app/config.py`, `app/settings.py`, `app/theme.py`, `app/gui/qtbase.py`
(Worker, Relay, show_error, set_status), `app/gui/style.py` and the generated
`app/gui/ui/ui_*.py` forms. The general libraries PySide6, matplotlib and
numpy are left out too.

The arrows are split over three diagrams, each arrow drawn once. A module that
several of them need appears in each. The order of the boxes and arrows below sets
the paths the arrows take, so keep it when editing.

### 2.1 Start-up and main window

```mermaid
flowchart LR

    subgraph wf["app/waveforms"]
        raster["raster.py<br/>get_scan"]
    end

    subgraph gui["app/gui"]
        startup["startup.py<br/>options, Qt application,<br/>settings check"]
        loader["auto_loader.py<br/>AutoLoader"]
        App["app.py<br/>App window"]
        selector["selector_tab.py"]
        devcheck["device_check.py<br/>DevicesTab"]
        title["title_page.py"]
        sigtab["signal_tab.py"]

        subgraph g_img["imaging/"]
            im_page["page.py<br/>ImagingPage"]
        end
        mainwin["main_window.py<br/>MainWindow"]

        subgraph g_cl["coolled/"]
            cl_page["page.py<br/>CoolLEDPage"]
        end

        subgraph g_mydaq["mydaq/"]
            md_page["page.py<br/>WaveformGeneratorPage"]
            md_sess["session.py<br/>DeviceSession"]
        end

        subgraph g_tt["timetagger/"]
            tt_page["page.py<br/>TimeTaggerPage"]
        end

        subgraph g_sc["microscope/"]
            sc_tab["tab.py<br/>MicroscopeTab"]
        end
        themesw["theme_switch.py"]
        loadscr["loading_screen.py<br/>LoadingScreen"]
    end
    run["app/app.py<br/>Application"]
    main["main.py"]

    subgraph hw["app/hardware"]
        h_mydaq["mydaq.py"]
        h_ports["ports.py<br/>COM / USB port list"]
        h_cl["coolled.py<br/>pE-4000"]
        h_scope["microscope.py"]
    end

    %% entry point
    main --> run
    run --> mainwin
    run --> App
    run --> startup
    startup --> raster

    %% start-up: scan the ports, connect what is supported
    mainwin --> loadscr
    loader -.-> loadscr
    loader --> h_ports
    mainwin -.-> title
    loader -.-> h_cl
    loader -.-> h_mydaq
    loader -.-> h_scope
    loadscr --> title

    %% main window tabs
    App -.-> h_mydaq
    App --> title
    App --> sc_tab
    App --> sigtab
    App --> themesw
    App --> devcheck
    App --> selector
    App --> loader
    App --> md_page
    App --> im_page
    App --> tt_page
    App --> cl_page
    App --> md_sess
```

### 2.2 Waveform Generator, Imaging and signals

```mermaid
flowchart LR

    subgraph pl["app/plotting"]
        compare["compare.py"]
        beam["beam_path.py"]
        ao["ao_outputs.py"]
    end

    subgraph hw["app/hardware"]
        h_loop["loopback.py"]
        h_axes["scan_axes.py<br/>X / Y channels"]
        h_mydaq["mydaq.py"]
    end
    nidaqmx[("nidaqmx")]

    subgraph gui["app/gui"]

        subgraph g_mydaq["mydaq/"]
            md_dev["device_panel.py"]
            md_out["outputs.py"]
            md_sess["session.py<br/>DeviceSession"]
            md_page["page.py<br/>WaveformGeneratorPage"]
        end
        sigtab["signal_tab.py"]

        subgraph g_img["imaging/"]
            im_page["page.py<br/>ImagingPage"]
            im_scan["scan_panel.py"]
            im_dc["dc_panel.py"]
            im_loop["loopback_panel.py"]
        end
        channel["channel_panel.py"]
    end

    subgraph wf["app/waveforms"]
        signals["signals.py"]
        raster["raster.py<br/>get_scan"]
    end

    %% waveform generator (myDAQ / mioDAQ)
    md_sess --> h_mydaq
    md_page --> md_dev
    md_out --> signals
    md_out --> channel
    md_page -.-> h_mydaq
    md_dev --> h_mydaq
    md_page --> md_out
    md_out --> raster

    %% waveforms -> hardware
    raster -.-> h_mydaq

    %% hardware -> SDKs
    h_mydaq --> nidaqmx

    %% scan config / signal tab
    sigtab --> channel
    sigtab --> raster
    sigtab --> signals
    sigtab -.-> h_mydaq
    sigtab --> ao
    sigtab --> beam
    channel --> signals

    %% imaging
    im_loop --> raster
    im_dc --> raster
    im_scan --> raster
    im_page --> im_scan
    im_page --> im_dc
    im_loop --> h_mydaq
    im_dc --> h_axes
    im_page -.-> h_mydaq
    im_page --> im_loop
    im_loop --> compare
    im_loop --> h_axes
    im_loop --> h_loop
```

### 2.3 Time Tagger, microscope and light source

```mermaid
flowchart LR

    subgraph gui["app/gui"]

        subgraph g_sc["microscope/"]
            sc_tab["tab.py<br/>MicroscopeTab"]
            sc_mmw["mm_widgets/<br/>copied from pymmcore-widgets"]
            sc_conn["connect_panel.py"]
            sc_shut["shutter_panel.py"]
            sc_wid["device_widgets_panel.py"]
            sc_base["base.py<br/>ScopePanel"]
            sc_sess["session.py<br/>ScopeSession"]
            sc_props["properties_panel.py"]
            sc_lamp["lamp_panel.py"]
            sc_focus["focus_panel.py"]
        end

        subgraph g_cl["coolled/"]
            cl_conn["connect_panel.py"]
            cl_all["all_panel.py"]
            cl_sess["session.py<br/>LightSession"]
            cl_out["outputs_panel.py"]
            cl_chan["channel_panel.py"]
            cl_unit["unit_panel.py"]
            cl_page["page.py<br/>CoolLEDPage"]
            cl_base["base.py<br/>LightPanel"]
        end

        subgraph g_tt["timetagger/"]
            tt_set["settings_panel.py"]
            tt_sess["session.py<br/>TaggerSession"]
            tt_page["page.py<br/>TimeTaggerPage"]
            tt_conn["connect_panel.py"]
            tt_counts["counts_panel.py"]
        end
    end

    subgraph hw["app/hardware"]
        h_scope["microscope.py"]
        h_cl["coolled.py<br/>pE-4000"]
        h_tt["timetagger.py"]
    end
    pymm[("pymmcore / pymmcore-plus")]
    swabian[("Swabian.TimeTagger")]

    %% time tagger
    tt_page --> tt_counts
    tt_sess --> h_tt
    tt_page --> tt_set
    tt_page --> tt_conn
    tt_conn -.-> h_tt
    tt_page --> tt_sess

    %% microscope GUI -> its copied widgets (bypass app/hardware,
    %% built on the session's core after a connect)
    sc_props --> sc_mmw
    sc_wid --> sc_mmw
    sc_mmw --> pymm

    %% microscope
    sc_tab --> sc_conn
    sc_props --> sc_base
    sc_tab --> sc_focus
    sc_lamp --> sc_base
    sc_tab --> sc_lamp
    sc_tab --> sc_shut
    sc_tab --> sc_props
    sc_sess --> h_scope
    sc_tab --> sc_wid
    sc_tab --> sc_sess
    sc_focus --> sc_base
    sc_tab -.-> h_scope
    sc_base --> sc_sess
    sc_shut --> sc_base
    sc_lamp -.-> h_scope
    sc_shut -.-> h_scope
    sc_wid --> sc_base

    %% light source (CoolLED pE-4000)
    cl_all --> cl_base
    cl_out --> cl_base
    cl_page --> cl_unit
    cl_page --> cl_all
    cl_unit --> cl_base
    cl_page --> cl_out
    cl_page --> cl_conn
    cl_page --> cl_chan
    cl_page --> cl_sess
    cl_page -.-> h_cl
    cl_chan --> cl_base
    cl_out -.-> h_cl
    cl_chan -.-> h_cl
    cl_sess --> h_cl
    h_cl --> h_scope
    cl_conn -.-> h_cl

    %% hardware -> SDKs
    h_scope --> pymm
    h_cl --> pymm
    h_tt --> swabian
```

## 3. Build, test and release

```mermaid
flowchart LR
    ui_src["app/gui/ui/*.ui<br/>edited in Qt Designer"]
    hook["tools/lab_pc_job_hook.ps1<br/>copy on the lab PC runs<br/>before every job: refuses<br/>jobs not from master<br/>or owner-approved"]
    gate["tests.yml on lab PC<br/>waits for owner approval,<br/>merge with master,<br/>pytest --hardware analog<br/>in the lab PC's venv (CI_PYTHON)"]
    ui_py["app/gui/ui/ui_*.py<br/>generated, never edited"]
    local["tools/build_app.cmd<br/>local build of the working tree"]
    install["lab PC install<br/>ProgramData folder +<br/>Public desktop shortcut"]
    master["master"]
    prepush["tools/pre_push.ps1<br/>git pre-push hook:<br/>pytest without hardware"]
    dependabot["Dependabot<br/>monthly PR updating<br/>GitHub Actions versions"]
    build["build-exe.yml on lab PC<br/>PyInstaller with<br/>tools/QuantumController.spec,<br/>in the lab PC's venv (CI_PYTHON)"]
    branch["feature branch"]
    flag["flag-github-changes.yml<br/>GitHub-hosted: fails a PR<br/>changing .github/<br/>not made by the owner"]
    local_install["this PC's install<br/>LOCALAPPDATA folder +<br/>your desktop shortcut"]

    ui_src -->|"tools/build_ui.py<br/>pyside6-uic"| ui_py

    prepush -->|"PR into master"| flag
    gate -->|"all tests pass:<br/>push tested commit,<br/>delete to-master/* or<br/>Dependabot branch"| master
    hook -->|"checks each job"| build
    dependabot --> gate
    branch -->|"git push"| prepush
    prepush -->|"PR into master<br/>or push to-master/*<br/>(owner only)"| gate
    dependabot -->|"always flagged"| flag
    branch -->|"Run workflow by hand:<br/>tests only, no push"| gate
    flag -->|"warns before<br/>owner approves"| gate
    master --> build
    hook -->|"checks each job"| gate
    build --> install
    local --> local_install
```
