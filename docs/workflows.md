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
any device is touched, with the window already open. A scan that needs more
voltage than the outputs allow does not stop the start: Run refuses it (2.4).

```mermaid
flowchart TD
    start(["main.py: Application()"])
    args["make the QApplication"]
    window["open the main window<br/>with the loading panel"]
    imports["import app/gui/app.py<br/>(takes seconds)"]
    settings{"settings valid?"}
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
    known{"does its USB ID<br/>say what it is?"}
    ask["RS-232 port: ask the instruments<br/>not found yet, in the background<br/>(not on the shutter's port)"]
    supported{"supported device,<br/>not handled yet?"}
    skip["skipped"]
    next["next port"]
    connect["connect it: its page's startup()<br/>wait for the result:<br/>loaded or not loaded"]
    rest{"for each supported device<br/>that no port showed:<br/>found only by asking,<br/>and there is no RS-232 port?"}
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
    known -->|"no: RS-232"| ask --> supported
    known -->|yes| supported
    supported -->|no| skip --> next
    supported -->|yes| connect --> next
    next --> more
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
- No instrument is tied to a port name. A USB device reports its own vendor and
  product number. An RS-232 port can't tell what is connected, so the app asks: it
  sends the version question of a Nikon controller (`rVEN`, 9600 baud) and waits up
  to 0.5 s for its answer (`ask_microscope` in `app/hardware/microscope.py`). It
  stops asking once the microscope is found.
- Only plain RS-232 ports and general USB-to-RS-232 adapters are asked
  (`Port.anonymous` in `app/hardware/ports.py`), not other USB devices or Bluetooth.
- The shutter's port is a setting, `SHUTTER_PORT`, and is never asked: its driver
  can't answer and would act on the question. If no port answers, the shutter is
  still loaded.
- **Connect** on the NikonTE2000 page looks for the microscope in the same way.

| Instrument | Recognized by |
| --- | --- |
| Waveform Generator (mioDAQ) | USB vendor 3923 |
| Time Tagger | USB vendor 151F |
| CoolLED pE-4000 | its USB vendor and product (`coolled.USB_VID_PID`) |
| Flipper Mirrors | their USB vendor and product, and a serial number that starts with 37 (`flipper.serial_on`). All of them are connected at the first one's port |
| NikonTE2000 | its answer on an RS-232 port |

The **Devices** tab lists the results. They also set the label of the selected scan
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
| Imaging live view | 16 ms | an Imaging run is recorded or played back |
| Photon counts | 100 ms, within the live view's timer | an Imaging run counts photons |
| Time Tagger count plot | 100 ms | counting |
| pE-4000 state | 2 s | connected, and no command is waiting |
| Flipper mirrors' positions | 1 s, or 100 ms while one moves | at least one is connected, and no command is waiting |

### 2.4 Measurement branches

What can be chosen in the **Scan config** tab and which measurements exist. Only
Imaging has controls: G2 and Lifetime are still empty pages. The Time Tagger's
live count rate is measured on its own page in **Instruments**. **Wave Preview** only
draws the scan signals, with the scan settings in use, while it is shown.

```mermaid
flowchart TD
    tabs{"tab"}
    mode{"Mode"}
    instrument{"Instrument"}
    blank["blank choice:<br/>title page"]
    imaging["Imaging<br/>(needs the Waveform Generator)"]
    g2["G2<br/>empty page"]
    life["Lifetime<br/>empty page"]
    size["Scan size, step,<br/>exposure time per pixel<br/>and serpentine on / off<br/>saved in settings.toml"]
    dc["X / Y by hand<br/>fixed voltages"]
    run["Run: send the scan signal,<br/>record it back and count the<br/>photons of each pixel"]
    gen["Waveform Generator<br/>play waves until stopped,<br/>set digital lines"]
    tagger["Time Tagger<br/>live count rate of<br/>one or two channels"]
    scope["NikonTE2000<br/>control only"]
    light["Light Source: pE-4000<br/>control only"]
    flip["Flipper Mirrors<br/>scan for them,<br/>flip each one"]
    preview["plot of the chosen<br/>scan signal, first lines"]

    tabs -->|"Scan config"| mode
    tabs -->|Instruments| instrument
    tabs -->|"Wave Preview"| preview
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
    instrument --> flip
```

An Imaging run (`app/gui/imaging/loopback_panel.py`, `app/hardware/loopback.py`)
records the voltages of the scan signal through the loopback wiring. The generator also pulses
a digital line, `STEP_PULSE_LINE` (`port0/line0`), at every step of the scan: once
per pixel. Each step is held for the exposure time per pixel (`EXPOSURE_MS`), and
the pulse is a short spike at its start (about 1 % of it: 25 µs at 2.5 ms). The device times the pulses itself, started by the analog output, and
the line ends LOW.

With a Time Tagger connected and a photon channel chosen, the run also makes a
photon image (`app/gui/imaging/photon_panel.py`). One Time Tagger input gets the
detector (`PHOTON_CHANNEL`), another the step pulse (`PULSE_CHANNEL`). The pulse
input gets the trigger level `PULSE_TRIGGER_V` when the Time Tagger connects or the
channel is chosen: at the tagger's own 0.5 V, interference counts as pulses. Before the
scan starts, the line is set LOW and the Time Tagger is told to count: from each
pulse on, for 99 % of the exposure time (`PIXEL_GATE` in
`app/hardware/timetagger.py`), so that a count has ended when the next pulse comes.
Further edges on the pulse channel, such as ringing, are ignored for the first half
of the exposure time (`PULSE_HOLDOFF`).
The first and last pixel of a line are held for two samples, but counted for one.
The counts are read by the live view's timer, and each pixel appears when the green
point, which is played back a little later than the scan, reaches it. At the end of a whole scan the number
and the spacing of the pulses are checked, and a red message says if they do not
fit. Meanwhile the Time Tagger's settings and connection are locked. Without a Time
Tagger, or with the photon channel Off, the run is the same without the image.

```mermaid
flowchart TD
    press(["Run pressed"])
    ready{"generator connected and free,<br/>with an output for X and Y?"}
    none(["nothing happens"])
    signal{"signal valid, and the scan<br/>within the output limit?"}
    busy["mark the generator busy:<br/>other panels lock"]
    play["background: play the signal once,<br/>record both inputs, pulse<br/>STEP_PULSE_LINE at every step"]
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
still shown. Before that it can only end at the check of the settings (2.1).

```mermaid
flowchart TD
    close(["main window closed"])
    stop["stop the port scan:<br/>connect nothing more"]
    img["Imaging: stop a running test<br/>and wait for it"]
    gen["Waveform Generator: stop,<br/>analog outputs to 0 V,<br/>driven digital lines LOW"]
    scope["Microscope: wait for a running call,<br/>close the shutter, lamp off,<br/>unload the devices (frees the COM ports)"]
    tagger["Time Tagger: wait for a running<br/>search or connection, free it"]
    light["pE-4000: LEDs and outputs off,<br/>unlock the pod, free the port"]
    flip["Flipper mirrors: wait for a running<br/>scan or command, free them<br/>(they stay where they are)"]
    loop["event loop returns"]
    jobs{"background jobs<br/>done within 2 s?"}
    normal(["normal exit"])
    forced(["end the process at once"])

    close --> stop --> img --> gen --> scope --> tagger --> light --> flip --> loop --> jobs
    jobs -->|yes| normal
    jobs -->|no| forced
```

- A failure while shutting one device down is printed, and the next ones are
  still shut down (`App.closeEvent` in `app/gui/app.py`).
- The forced end is for a device search that the NI driver can hold for minutes
  (`leave()` in `app/app.py`).

### 2.6 Threads over time

The **GUI thread** runs the event loop (2.3), draws, and handles every click and
timer. Slow device calls are given to **background threads** from Qt's thread
pool, one job each (`Worker` in `app/gui/qtbase.py`). A job starts at once if a
pool thread is free, and its result comes back to the GUI thread as an event.
In the diagrams time runs downwards, a solid arrow starts a job or sends
something, and a dashed arrow is its result.

| Background job | Started by | At the same time as itself? |
| --- | --- | --- |
| List the ports | start-up | no: runs once |
| Search for NI devices | start-up, **Refresh** | no: a second request waits for the same search |
| Time Tagger: search or connect | start-up, **Refresh**, **Connect** | no: refused while one runs |
| Ask an RS-232 port | the port scan | no: one port at a time |
| Microscope: find, connect, read or write | start-up, **Connect**, its controls except the turrets | no: refused while one runs |
| pE-4000: connect, command or read | start-up, **Connect**, any control, every 2 s | no: commands queue up in order |
| Flipper mirrors: scan, start a flip or read all | start-up, **Scan for mirrors**, a mirror's button, every 1 s (100 ms while one moves) | no: commands queue up in order |
| Imaging run | **Run** | no: the generator is busy |

Different rows can run in parallel. The GUI thread does these itself, so the
window waits for them: connecting the mioDAQ (about 1 s), setting its
voltages and digital lines, the 200 ms grid measurement, the microscope's turrets
(nosepiece, optical path, filter block), and the Time Tagger's settings, count
plot and photon image.

**Start-up**, with every device plugged in. The scan waits for each device
before it goes to the next port, but the GUI thread stays free meanwhile.

```mermaid
sequenceDiagram
    participant G as GUI thread
    participant P as Port list
    participant M as Microscope
    participant L as pE-4000
    participant N as NI search
    participant T as Time Tagger
    participant F as Flipper mirrors

    G->>P: list the ports
    P-->>G: ports
    Note over G: each port is shown for 200 ms,<br/>COM ports first, then USB
    G->>M: connect
    M-->>G: loaded
    G->>L: connect
    L-->>G: loaded
    G->>N: search
    N-->>G: devices found
    Note over G: connects the generator itself
    G->>T: search
    T-->>G: serial numbers
    G->>T: connect
    T-->>G: loaded
    G->>F: scan and connect all
    F-->>G: loaded
    Note over G: 2 s later: show the tabs
```

The order of the devices follows their ports. Devices that no port showed are
searched for after the last port, **in parallel**:

```mermaid
sequenceDiagram
    participant G as GUI thread
    participant N as NI search
    participant T as Time Tagger

    par
        G->>N: search
    and
        G->>T: search
    end
    Note over G: waits for all, at most 3 s,<br/>then lists what is missing
    T-->>G: none found
    N-->>G: may answer later:<br/>the result is still used
```

**While the app is used**, these can all go on at once:

```mermaid
sequenceDiagram
    participant G as GUI thread
    participant I as Imaging run
    participant L as pE-4000
    participant M as Microscope

    par Imaging run
        G->>I: Run pressed
        loop until the whole signal is sent
            I-->>G: piece of the recording, every 0.1 s
            Note over G: draws it, a frame every 16 ms
        end
        opt Stop pressed
            G->>I: stop: seen at the next piece
        end
        I-->>G: result, outputs at 0 V
    and pE-4000, every 2 s if no command waits
        G->>L: read the state
        L-->>G: state
    and Microscope control used
        G->>M: write, then read back
        Note over G,M: microscope controls greyed out
        M-->>G: values
    and Time Tagger counting
        Note over G: reads and plots the counts<br/>every 100 ms, no background job
    end
```

**On closing**, the GUI thread waits for the running jobs one after the other,
so the window can take a moment to close:

```mermaid
sequenceDiagram
    participant G as GUI thread
    participant I as Imaging run
    participant M as Microscope
    participant T as Time Tagger
    participant L as pE-4000
    participant F as Flipper mirrors
    participant S as Port list, NI search

    G->>I: stop
    I-->>G: ended, outputs at 0 V
    Note over G: closes the generator
    M-->>G: running call ended
    Note over G: closes the shutter, lamp off,<br/>unloads the microscope
    T-->>G: running search or connection ended
    Note over G: frees the Time Tagger
    L-->>G: running command ended
    Note over G: LEDs off, frees the port
    F-->>G: running scan or command ended
    Note over G: frees the mirrors
    Note over G,S: waits at most 2 s for these,<br/>then ends the program without them
```

Who waits for whom:

- **The microscope and the pE-4000** both use Micro-Manager. Only one of them
  can load or unload devices at a time (`DRIVER_LOCK` in
  `app/hardware/microscope.py`); the other waits. Normal reads and commands do
  not wait for each other.
- **Imaging and the Waveform Generator page** share one generator. While one
  uses it, the other is greyed out, and the grid measurement pauses. The digital
  lines stay usable during an Imaging run, except the one it pulses.
- **The GUI thread** never waits for a background job, except on closing and on
  disconnecting the pE-4000 while a command runs. It can also wait for
  `DRIVER_LOCK`.
- **Playing waves and counting** go on in the device and its driver, without a
  background job of the app.
