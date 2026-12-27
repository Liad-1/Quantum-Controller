# Quantum Controller — workflows

How a change is tested, released and installed, and what the app does from start
to exit. The modules themselves are drawn in [architecture.md](architecture.md).

## 1. Build, test and release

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
    flag["flag-github-changes.yml<br/>GitHub-hosted: fails a PR<br/>changing protected files<br/>(.github/, requirements, …)<br/>not made by the owner<br/>or Dependabot"]
    local_install["this PC's install<br/>LOCALAPPDATA folder +<br/>your desktop shortcut"]

    ui_src -->|"tools/build_ui.py<br/>pyside6-uic"| ui_py

    prepush -->|"PR into master"| flag
    gate -->|"all tests pass:<br/>push tested commit,<br/>delete to-master/* or<br/>Dependabot branch"| master
    hook -->|"checks each job"| build
    dependabot --> gate
    branch -->|"git push"| prepush
    prepush -->|"PR into master<br/>or push to-master/*<br/>(owner only)"| gate
    dependabot -->|"allowed"| flag
    branch -->|"Run workflow by hand:<br/>tests only, no push"| gate
    flag -->|"warns before<br/>owner approves"| gate
    master --> build
    hook -->|"checks each job"| gate
    build --> install
    local --> local_install
```

## 2. Software workflow

What the app does from `python main.py` (or the desktop shortcut) until it exits.

### 2.1 Whole run

`Application` in `app/app.py` is the whole run. The settings are checked before
any device is touched, with the window already open.

```mermaid
flowchart TD
    start(["main.py: Application()"])
    args["read the options (--debug)<br/>make the QApplication"]
    window["open the main window<br/>with the loading panel"]
    imports["import app/gui/app.py<br/>(takes seconds)"]
    settings{"settings file and<br/>scan grid valid?"}
    error["error message"]
    build["build App:<br/>pages, sessions, AutoLoader"]
    scan["queue the start-up port scan<br/>(2.2)"]
    loop["Qt event loop<br/>(2.3)"]
    closed{"window closed?"}
    shutdown["shut the devices down<br/>and end (2.5)"]
    exit1(["exit, code 1"])

    start --> args --> window --> imports --> settings
    settings -->|no| error --> exit1
    settings -->|yes| build --> scan --> loop --> closed
    closed -->|no| loop
    closed -->|yes| shutdown
```

### 2.2 Start-up port scan

`AutoLoader` in `app/gui/auto_loader.py`, shown by `LoadingScreen` in
`app/gui/loading_screen.py`. It runs inside the event loop.

```mermaid
flowchart TD
    list["list the COM ports and USB devices<br/>(list_ports, in the background)"]
    more{"a port left?"}
    show["show the port for 200 ms"]
    known{"supported device?<br/>(USB ID or fixed COM port)"}
    skip["skipped"]
    connect["connect it: its page's startup()<br/>wait for the result:<br/>loaded or not loaded"]
    rest{"for each supported device<br/>that no port showed:<br/>known only by its COM port,<br/>and the ports were listed?"}
    absent["not found"]
    search["search with its own driver,<br/>all at the same time"]
    wait["wait until all have answered,<br/>at most 3 s"]
    all{"every supported<br/>device loaded?"}
    stay["panel stays and names<br/>what is missing"]
    auto["show the list for 2 s"]
    button["Open the app now pressed"]
    tabs(["show the app's tabs"])

    list -->|listed| more
    list -->|failed| rest
    more -->|yes| show --> known
    known -->|"no, or already handled"| skip --> more
    known -->|yes| connect --> more
    more -->|no| rest
    rest -->|yes| absent --> all
    rest -->|no| search --> wait --> all
    all -->|yes| auto --> tabs
    all -->|no| stay --> button --> tabs
    stay -->|"a late search ends"| all
```

- **Open the app now** also works earlier, during the scan; loading then goes on
  in the background.
- The 3 s limit is only for the driver searches. A device found on a port is
  waited for without a limit.
- Nothing is sent to a device that is not recognized.

| Instrument | Recognized by |
| --- | --- |
| Waveform Generator (myDAQ, mioDAQ) | USB vendor 3923 |
| Time Tagger | USB vendor 151F |
| CoolLED pE-4000 | its USB vendor and product (`coolled.USB_VID_PID`) |
| NikonTE2000 | COM4 or COM5 being present |

Without `--debug`, the results also set the label of the selected scan
(`SCAN_REQUIREMENTS` in `app/config.py`): **Online** if each role (optics, photon
counter, waveform generator) has an available device, **Checking** while one is
still being looked for, else **Offline**. It is only a label: it does not lock
the scan's controls.

### 2.3 General loop

There is no loop of the app's own: Qt's event loop waits for the next event and
runs its handler on the GUI thread. Most slow device calls run on a background
thread (`Worker` in `app/gui/qtbase.py`).

```mermaid
flowchart TD
    wait(["wait for the next event"])
    event{"which event?"}
    user["click or typed value:<br/>run its handler"]
    timer["timer:<br/>read a device or redraw"]
    result["result of a background job:<br/>update the session"]
    slow{"slow device call?"}
    worker["Worker: run it on<br/>a background thread"]
    refresh["session emits changed:<br/>panels refresh, or grey out<br/>while busy"]
    leave(["shut down (2.5)"])

    wait --> event
    event -->|user| user --> slow
    event -->|timer| timer --> slow
    event -->|"job ended (Relay)"| result --> refresh
    event -->|"window closed"| leave
    slow -->|yes| worker --> refresh
    slow -->|no| refresh
    refresh --> wait
    worker -.->|"later: its result"| event
```

Timers that repeat:

| Timer | Every | Active while |
| --- | --- | --- |
| Imaging grid: measure X / Y | 200 ms | no Imaging run is shown (measures only if the generator is connected and free) |
| Imaging live view | 16 ms, or `LIVE_POINT_MS` if set | an Imaging run is recorded or played back |
| Time Tagger count plot | 100 ms | counting |
| pE-4000 state | 2 s | connected, and no command is waiting |

### 2.4 Measurement branches

What can be chosen in the **Scan config** tab and which measurements exist. Only
Imaging has controls: G2 and Lifetime are still empty pages. The Time Tagger's
count rate is measured on its own page in **Instruments**.

```mermaid
flowchart TD
    tabs{"tab"}
    mode{"Mode"}
    instrument{"Instrument"}
    blank["blank choice:<br/>title page"]
    imaging["Imaging<br/>(needs the Waveform Generator)"]
    g2["G2<br/>empty page"]
    life["Lifetime<br/>empty page"]
    size["Scan size and step<br/>saved in settings.toml"]
    dc["X / Y by hand<br/>fixed voltages"]
    run["Run: send the scan signal<br/>and record it back"]
    gen["Waveform Generator<br/>play waves until stopped,<br/>set digital lines"]
    tagger["Time Tagger<br/>live count rate of<br/>one or two channels"]
    scope["NikonTE2000<br/>control only"]
    light["Light Source: pE-4000<br/>control only"]

    tabs -->|"Scan config"| mode
    tabs -->|Instruments| instrument
    mode --> blank
    mode --> imaging
    mode --> g2
    mode --> life
    imaging --> size
    imaging --> dc
    imaging --> run
    instrument --> gen
    instrument --> tagger
    instrument --> scope
    instrument --> light
```

An Imaging run (`app/gui/imaging/loopback_panel.py`, `app/hardware/loopback.py`)
records the voltages of the scan signal through the loopback wiring. It does not
read the Time Tagger, so it makes no photon image yet.

```mermaid
flowchart TD
    press(["Run pressed"])
    ready{"generator connected and free,<br/>with an output for X and Y?"}
    none(["nothing happens"])
    signal{"signal valid?"}
    busy["mark the generator busy:<br/>other panels lock"]
    play["background: play the signal once,<br/>record both inputs"]
    live["live view, playing<br/>the recording back"]
    end_{"how did it end?"}
    zero0["outputs at 0 V"]
    table["analyze: gain, offset, noise<br/>show the results table"]
    stopped["Stopped.<br/>no results"]
    err["error message;<br/>disconnect the generator<br/>if it stopped working"]
    free(["generator free,<br/>back to the idle grid"])
    invalid(["error message"])

    press --> ready
    ready -->|no| none
    ready -->|yes| signal
    signal -->|no| invalid
    signal -->|yes| busy --> play
    play -.->|"pieces of the recording"| live
    play --> zero0 --> end_
    end_ -->|"whole signal sent"| table --> free
    end_ -->|"Stop pressed"| stopped --> free
    end_ -->|error| err --> free
```

If the outputs cannot be set back to 0 V, the run ends as an error that says so
(`DeviceLost`).

### 2.5 Exit

The run ends when the main window is closed, also while the loading panel is
still shown. Before that it can only end at the check of the settings (2.1) or
the command line options (`--help`, or a bad one).

```mermaid
flowchart TD
    close(["main window closed"])
    stop["stop the port scan:<br/>connect nothing more"]
    img["Imaging: stop a running test<br/>and wait for it"]
    gen["Waveform Generator: stop,<br/>analog outputs to 0 V,<br/>driven digital lines LOW"]
    scope["Microscope: wait for a running call,<br/>unload the devices (frees COM4, COM5)"]
    tagger["Time Tagger: wait for a running<br/>search or connection, free it"]
    light["pE-4000: LEDs and outputs off,<br/>unlock the pod, free the port"]
    loop["event loop returns"]
    jobs{"background jobs<br/>done within 2 s?"}
    normal(["normal exit"])
    forced(["end the process at once"])

    close --> stop --> img --> gen --> scope --> tagger --> light --> loop --> jobs
    jobs -->|yes| normal
    jobs -->|no| forced
```

- A failure while shutting one device down is printed, and the next ones are
  still shut down (`App.closeEvent` in `app/gui/app.py`).
- The forced end is for a device search that the NI driver can hold for minutes
  (`leave()` in `app/app.py`).
