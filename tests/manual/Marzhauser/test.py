"""
Control a Marzhauser TANGO Desktop XY stage from a PC.

The serial port is opened through Micro-Manager's SerialManager adapter in
drivers/micromanager, as the app does, so pyserial is not needed. Run it with
the project's Python (quantum-venv).

    python tango_stage.py --simulate                 try the window with no hardware
    python tango_stage.py list                       list serial ports
    python tango_stage.py info    --port COM5        read-only check, nothing moves
    python tango_stage.py buttons --port COM5        F1 = fast XY, F4 = slow XY
    python tango_stage.py gui     --port COM5        mouse / keyboard control

From your own code:

    from tango_stage import TangoStage
    with TangoStage("COM5") as stage:
        print(stage.position())            # mm
        stage.move_by(0.010, 0)            # 10 um in X
        for i, x, y in stage.raster(5, 5, step=0.002):
            measure(x, y)                  # your measurement

Units everywhere: mm and mm/s.

Safety: PC moves are limited to a square around the position at start-up
(--range, default +/-5 mm). The physical joystick is NOT limited by this.
If the USB link drops while the stage is jogging, the program cannot stop it:
use the power switch on the controller.
"""
from __future__ import annotations

import argparse
import os
import queue
import sys
import threading
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))

from app.hardware.ports import list_ports  # noqa: E402

BAUD = 57600


class TangoError(RuntimeError):
    pass


ERRORS = {
    1: "invalid axis name", 2: "no executable instruction", 4: "invalid instruction",
    5: "value out of range", 6: "wrong number of parameters", 7: "! or ? missing",
    11: "move not possible while joystick is enabled", 12: "limit switch active",
    27: "emergency stop active", 29: "motor amplifiers are off",
}


# --------------------------------------------------------------------------
# Serial port, through Micro-Manager
# --------------------------------------------------------------------------
class MMPort:
    TIMEOUT = 0.1  # longest wait of one read_until, in s

    def __init__(self, port):
        from app.config import MM_PATH
        from app.hardware.microscope import find_mm, new_core, unload_all
        self.port, self._unload_all, self._buf = port, unload_all, b""
        self._id = self._hardware_id()
        if self._id is None:
            raise TangoError("There is no port %s (see the 'list' action)" % port)
        self.core = new_core(find_mm(MM_PATH))
        try:
            self.core.loadDevice(port, "SerialManager", port)
            for prop, value in {"BaudRate": str(BAUD), "DataBits": "8", "Parity": "None",
                                "StopBits": "1", "Handshaking": "Off", "DTR": "Enable"}.items():
                self.core.setProperty(port, prop, value)
            self.core.initializeDevice(port)
        except Exception as e:
            self.close()
            raise TangoError("Cannot open %s. Is another program using it? (%s)" % (port, e)) from e

    def _hardware_id(self):
        """What is plugged in at this port, None if the port is gone."""
        return next((p.hardware_id for p in list_ports() if p.name == self.port), None)

    def write(self, data):
        self.core.writeToSerialPort(self.port, data)

    def _receive(self):
        """Add what has arrived to the buffer; does not wait."""
        chars = self.core.readFromSerialPort(self.port)
        self._buf += "".join(chars).encode("ascii", "replace")

    def read_until(self, end):
        """Up to and including `end`, or what there is after TIMEOUT."""
        deadline = time.monotonic() + self.TIMEOUT
        while True:
            self._receive()
            line, sep, rest = self._buf.partition(end)
            if sep:
                self._buf = rest
                return line + sep
            if time.monotonic() >= deadline:
                break
            time.sleep(0.001)
        # Micro-Manager reports an unplugged cable only as silence
        if self._hardware_id() != self._id:
            raise ConnectionError("%s was unplugged" % self.port)
        self._buf = b""
        return line

    def reset_input_buffer(self):
        self._receive()
        self._buf = b""

    def close(self):
        self._unload_all(self.core)


# --------------------------------------------------------------------------
# Controller
# --------------------------------------------------------------------------
class TangoStage:
    def __init__(self, port=None, safe_range=5.0, simulate=False, timeout=1.0):
        self._lock = threading.RLock()
        self._timeout = timeout
        self._undo = []
        if simulate:
            self._ser = FakeTango()
        else:
            self._ser = MMPort(port)
        try:
            self._send("")  # flush any half-typed command in the controller
            time.sleep(0.05)
            self.version = self.query("?version", self._parse_version)
            self._send("!autostatus 0")  # no unsolicited messages; not stored
            old_dim = self.query("?dim", lambda s: self._floats(s, 2))
            self._undo.append("!dim %d %d" % (old_dim[0], old_dim[1]))
            self.command("!dim 9 9")  # mm and mm/s
            old_vel = self.query("?vel", lambda s: self._floats(s, 2))
            self._undo.insert(0, "!vel %g %g" % (old_vel[0], old_vel[1]))
            x, y = self.position()
            self.set_safe_area(x - safe_range, x + safe_range,
                               y - safe_range, y + safe_range)
        except BaseException:
            self._ser.close()
            raise

    # -- low level ---------------------------------------------------------
    @staticmethod
    def _parse_version(line):
        if "TANGO" not in line.upper():
            raise ValueError(line)
        return line

    @staticmethod
    def _floats(line, n):
        values = [float(v) for v in line.split()]
        if len(values) < n:
            raise ValueError(line)
        return values[:n]

    def _send(self, text):
        with self._lock:
            self._ser.write((text + "\r").encode("ascii"))

    def query(self, text, parse=str, timeout=None):
        """Send a question and return parse(answer). Unparsable lines are skipped."""
        with self._lock:
            self._ser.reset_input_buffer()
            self._send(text)
            end = time.monotonic() + (timeout or self._timeout)
            buf = b""
            while time.monotonic() < end:
                buf += self._ser.read_until(b"\r")
                if not buf.endswith(b"\r"):
                    continue
                line, buf = buf.decode("ascii", "replace").strip(), b""
                if line:
                    try:
                        return parse(line)
                    except ValueError:
                        pass
            raise TangoError("No valid answer to '%s'. Is this the right port?" % text)

    def command(self, text):
        """Send an instruction and raise if the controller rejects it."""
        with self._lock:
            self._send(text)
            code = self.query("?err", lambda s: int(s.split()[0]))
            if code:
                self._send("!err")
                raise TangoError("'%s' rejected: error %d (%s)"
                                 % (text, code, ERRORS.get(code, "see manual")))

    # -- state -------------------------------------------------------------
    def position(self):
        return tuple(self.query("?pos", lambda s: self._floats(s, 2)))

    def status(self):
        """One letter per axis: @ ready, J joystick, M moving, S limit switch."""
        return self.query("?statusaxis")

    def is_moving(self):
        return "M" in self.status()[:2]

    def keys_pressed(self):
        """Which of F1..F4 were pressed since the last call, e.g. [0, 1, 0, 0]."""
        return [int(v) for v in self.query("?keyl", lambda s: self._floats(s, 4))]

    # -- moves -------------------------------------------------------------
    def set_safe_area(self, xmin, xmax, ymin, ymax):
        self.area = (xmin, xmax, ymin, ymax)

    def set_speed(self, mm_s):
        """Speed for move_to / move_by."""
        self.command("!vel %.4f %.4f" % (mm_s, mm_s))

    def move_to(self, x, y, wait=True):
        xmin, xmax, ymin, ymax = self.area
        if not (xmin <= x <= xmax and ymin <= y <= ymax):
            raise ValueError("(%.4f, %.4f) mm is outside the safe area "
                             "X %.3f..%.3f, Y %.3f..%.3f" % (x, y, *self.area))
        self.command("!moa %.5f %.5f" % (x, y))
        if wait:
            self.wait()
            px, py = self.position()
            if abs(px - x) > 0.002 or abs(py - y) > 0.002:
                raise TangoError("Stopped at (%.4f, %.4f), target was (%.4f, %.4f). "
                                 "Status %s" % (px, py, x, y, self.status()))

    def move_by(self, dx, dy, wait=True):
        x, y = self.position()
        self.move_to(x + dx, y + dy, wait)

    def wait(self, timeout=60):
        end = time.monotonic() + timeout
        try:
            time.sleep(0.02)
            while self.is_moving():
                if time.monotonic() > end:
                    raise TangoError("Move timed out")
                time.sleep(0.02)
        except BaseException:  # includes Ctrl+C
            self.stop()
            raise

    def raster(self, nx, ny, step, settle=0.05):
        """Snake scan starting here. Yields (index, x, y) at every point."""
        x0, y0 = self.position()
        for i in range(nx * ny):
            row, col = divmod(i, nx)
            if row % 2:
                col = nx - 1 - col
            self.move_to(x0 + col * step, y0 + row * step)
            time.sleep(settle)
            yield (i, *self.position())

    def set_velocity(self, vx, vy):
        """Move continuously until changed. Always finish with (0, 0)."""
        self.command("!speed %.5f %.5f" % (vx, vy))

    def stop(self):
        with self._lock:
            self._send("!speed 0 0")
            self._send("a")

    # -- joystick ----------------------------------------------------------
    def enable_joystick(self, on=True):
        """Off also disables set_velocity (mouse jogging); move_to still works."""
        self.command("!joy %d" % (2 if on else 0))

    def configure_buttons(self, slow=0.2, fast=5.0):
        """F1 = fast XY, F4 = slow XY. Starts slow. Lost at power-off unless saved."""
        if not 0 < slow < fast <= 100:
            raise ValueError("Need 0 < slow < fast <= 100 mm/s")
        self.command("!sns 0")  # snapshot mode would take over F2
        self.command("!keyspeed x %.5f %.5f" % (slow, fast))
        self.command("!keyspeed y %.5f %.5f" % (slow, fast))
        self.command("!hdimode 1 0")  # separate buttons, not one toggle button
        self.command("!keymode 1")  # 1 = key speeds, start slow
        if int(self.query("?keymode", float)) != 1:
            raise TangoError("The controller did not accept the button mode")
        return self.button_speeds()

    def button_speeds(self):
        return {a: tuple(self.query("?keyspeed " + a, lambda s: self._floats(s, 2)))
                for a in "xy"}

    def save_to_controller(self):
        """Store ALL current controller settings permanently."""
        with self._lock:
            vel = self.query("?vel", lambda s: self._floats(s, 2))
            for text in self._undo:  # do not store our temporary units / speed
                self.command(text)
            try:
                def parse(line):
                    if "OK" not in line.upper():
                        raise ValueError(line)
                    return line
                self.query("!save", parse, timeout=5)
            finally:
                self.command("!dim 9 9")
                self.command("!vel %g %g" % tuple(vel))

    # -- closing -----------------------------------------------------------
    def close(self):
        try:
            self.stop()
            for text in self._undo:
                self.command(text)
            self._send("!autostatus 1")
        finally:
            self._ser.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


# --------------------------------------------------------------------------
# Simulated controller, for trying the program without hardware
# --------------------------------------------------------------------------
class FakeTango:
    def __init__(self):
        self.pos, self.jog, self.target = [0.0, 0.0], [0.0, 0.0], None
        self.par = {"dim": "2 2", "vel": "10 10", "keymode": "0", "sns": "0", "joy": "2",
                    "keyspeed x": "1 10", "keyspeed y": "1 10", "hdimode": "0" * 16}
        self.err, self.out, self.t, self.log = 0, b"", time.monotonic(), []

    def _advance(self):
        now = time.monotonic()
        dt, self.t = now - self.t, now
        for i in (0, 1):
            self.pos[i] += self.jog[i] * dt
        if self.target:
            d = [self.target[i] - self.pos[i] for i in (0, 1)]
            dist = (d[0] ** 2 + d[1] ** 2) ** 0.5
            reach = float(self.par["vel"].split()[0]) * dt
            if dist <= reach:
                self.pos, self.target = list(self.target), None
            else:
                self.pos = [self.pos[i] + d[i] * reach / dist for i in (0, 1)]

    def write(self, data):
        for text in data.decode().split("\r")[:-1]:
            self._handle(text.strip())

    def _say(self, text):
        self.out += text.encode() + b"\r"

    def _handle(self, c):
        self._advance()
        if not c:
            return
        self.log.append(c)
        w = c.lstrip("!?").split()
        if c == "?err":
            self._say(str(self.err))
            return
        self.err = 0
        if c == "?version":
            self._say("TANGO-SIMULATOR, Version 0.0")
        elif c == "?pos":
            self._say("%.4f %.4f" % tuple(self.pos))
        elif c == "?statusaxis":
            self._say(("MM" if self.target or any(self.jog) else "JJ") + "--.-")
        elif c == "?keyl":
            self._say("0 0 0 0")
        elif c == "!save":
            self._say("OK...")
        elif c == "a":
            self.target, self.jog = None, [0.0, 0.0]
        elif w[0] == "moa":
            self.target = [float(w[1]), float(w[2])]
        elif w[0] == "speed":
            self.jog = [float(w[1]), float(w[2])]
        elif c[0] == "?":
            self._say(self.par[" ".join(w)])
        elif w[0] == "keyspeed":
            self.par["keyspeed " + w[1]] = " ".join(w[2:])
        elif w[0] in self.par:
            self.par[w[0]] = " ".join(w[1:])
        elif w[0] not in ("err", "autostatus"):
            self.err = 4

    def read_until(self, end):
        line, sep, rest = self.out.partition(end)
        if not sep:
            time.sleep(0.01)
            return b""
        self.out = rest
        return line + sep

    def reset_input_buffer(self):
        self.out = b""

    def close(self):
        pass


# --------------------------------------------------------------------------
# Worker thread: the only place the window talks to the controller
# --------------------------------------------------------------------------
class Worker(threading.Thread):
    def __init__(self, stage):
        super().__init__(daemon=True)
        self.stage = stage
        self.jobs, self.messages = queue.Queue(), queue.Queue()
        self.stop_event, self.quit_event = threading.Event(), threading.Event()
        self.pos, self.state = stage.position(), ""
        self.failed = False
        self._jog, self._jog_time = (0.0, 0.0), 0.0
        self._sent = (0.0, 0.0)

    def jog(self, vx, vy):
        """Must be refreshed at least every 0.4 s, otherwise the stage stops."""
        self._jog, self._jog_time = (vx, vy), time.monotonic()

    def halt(self):
        self._jog = (0.0, 0.0)
        self.stop_event.set()

    def _wanted(self):
        """Requested velocity, slowed to zero towards the edge of the safe area."""
        if time.monotonic() - self._jog_time > 0.4:
            return (0.0, 0.0)
        out = []
        for i, v in enumerate(self._jog):
            lo, hi = self.stage.area[2 * i], self.stage.area[2 * i + 1]
            room = (hi - self.pos[i]) if v > 0 else (self.pos[i] - lo)
            cap = max(0.0, 3.0 * room)
            v = max(-cap, min(cap, v))
            out.append(v if abs(v) > 1e-4 else 0.0)
        return tuple(out)

    def _step(self):
        s = self.stage
        if self.stop_event.is_set():
            self.stop_event.clear()
            while not self.jobs.empty():
                self.jobs.get_nowait()
            s.stop()
            self._sent = (0.0, 0.0)
        wanted = self._wanted()
        if wanted != self._sent:
            if self._sent == (0.0, 0.0) and s.is_moving():
                s.stop()  # the mouse takes over from a running move
                s.wait(5)
            s.set_velocity(*wanted)
            self._sent = wanted
        moving = s.is_moving()
        if wanted == (0.0, 0.0) and not moving and not self.stop_event.is_set():
            try:
                job = self.jobs.get_nowait()
            except queue.Empty:
                pass
            else:
                job(s)
        self.pos, self.state = s.position(), s.status()

    def run(self):
        while not self.quit_event.is_set():
            try:
                self._step()
            except (TangoError, ValueError) as e:
                self.messages.put(str(e))
                try:
                    self.stage.stop()
                    self._sent = (0.0, 0.0)
                except Exception:
                    pass
                time.sleep(0.2)
            except Exception as e:  # serial link lost
                self.failed = True
                self.messages.put("CONNECTION LOST - if the stage is moving, switch "
                                  "the controller off. (%s)" % e)
                return
            time.sleep(0.02)


# --------------------------------------------------------------------------
# Window
# --------------------------------------------------------------------------
class App:
    PAD = 260

    def __init__(self, root, stage):
        import tkinter as tk
        from tkinter import messagebox, ttk
        self.tk, self.ttk, self.box = tk, ttk, messagebox
        self.root, self.stage, self.worker = root, stage, Worker(stage)
        self.drag, self.saved = None, []
        root.title("TANGO stage - " + stage.version[:40])
        root.resizable(False, False)

        left = ttk.Frame(root, padding=10)
        left.grid(row=0, column=0, sticky="n")
        right = ttk.Frame(root, padding=(0, 10, 10, 10))
        right.grid(row=0, column=1, sticky="n")

        # left: position, pad, stop
        self.pos_text = tk.StringVar()
        ttk.Label(left, textvariable=self.pos_text, font=("Consolas", 13)).pack()
        n = self.PAD
        self.pad = tk.Canvas(left, width=n, height=n, bg="#f2f4f7",
                             highlightthickness=1, highlightbackground="#8a94a3")
        self.pad.pack(pady=8)
        self.pad.create_line(n / 2, 0, n / 2, n, fill="#c5ccd6")
        self.pad.create_line(0, n / 2, n, n / 2, fill="#c5ccd6")
        self.knob = self.pad.create_oval(0, 0, 0, 0, fill="#2563eb", outline="")
        self._draw_knob(0, 0)
        ttk.Label(left, justify="center", text="Drag = move, release = stop\n"
                  "Wheel = Y step, Shift+wheel = X step\nArrow keys = one step").pack()
        tk.Button(left, text="STOP  (Esc / Space)", bg="#c81e1e", fg="white",
                  font=("Segoe UI", 12, "bold"), command=self.stop
                  ).pack(fill="x", pady=(8, 0), ipady=4)

        # right: settings
        mouse = ttk.LabelFrame(right, text="Mouse and keyboard", padding=8)
        mouse.pack(fill="x")
        self.max_speed = self._choice(mouse, 0, "Max speed (mm/s)",
                                      ["0.01", "0.05", "0.2", "1", "3", "5"], "0.2")
        self.step = self._choice(mouse, 1, "Step (um)",
                                 ["0.5", "1", "5", "10", "50", "100", "500"], "10")
        self.flip_x, self.flip_y = tk.BooleanVar(), tk.BooleanVar()
        ttk.Checkbutton(mouse, text="Flip X", variable=self.flip_x).grid(row=2, column=0)
        ttk.Checkbutton(mouse, text="Flip Y", variable=self.flip_y).grid(row=2, column=1)

        go = ttk.LabelFrame(right, text="Go to position (mm)", padding=8)
        go.pack(fill="x", pady=8)
        self.gx, self.gy = self._entry(go, 0, "X"), self._entry(go, 1, "Y")
        ttk.Button(go, text="Go", command=self.go_to).grid(
            row=2, column=0, columnspan=2, sticky="ew")

        mem = ttk.LabelFrame(right, text="Saved positions", padding=8)
        mem.pack(fill="x")
        self.listbox = tk.Listbox(mem, height=4, width=28, exportselection=False)
        self.listbox.grid(row=0, column=0, columnspan=2)
        ttk.Button(mem, text="Save current", command=self.remember).grid(row=1, column=0)
        ttk.Button(mem, text="Go to selected", command=self.recall).grid(row=1, column=1)

        keys = ttk.LabelFrame(right, text="Joystick buttons (mm/s)", padding=8)
        keys.pack(fill="x", pady=(8, 0))
        self.slow = self._entry(keys, 0, "F4 slow", "0.2")
        self.fast = self._entry(keys, 1, "F1 fast", "5")
        ttk.Button(keys, text="Apply", command=self.apply_keys).grid(row=2, column=0)
        ttk.Button(keys, text="Save permanently", command=self.save_keys
                   ).grid(row=2, column=1)

        self.msg = tk.StringVar(value="Ready. Safe area X %.2f..%.2f, Y %.2f..%.2f mm"
                                % stage.area)
        ttk.Label(root, textvariable=self.msg, wraplength=520, padding=(10, 0, 10, 8)
                  ).grid(row=1, column=0, columnspan=2, sticky="w")

        self.pad.bind("<ButtonPress-1>", self.on_drag)
        self.pad.bind("<B1-Motion>", self.on_drag)
        self.pad.bind("<ButtonRelease-1>", lambda e: self.release())
        self.pad.bind("<MouseWheel>", lambda e: self.on_wheel(e, 1 if e.delta > 0 else -1))
        self.pad.bind("<Button-4>", lambda e: self.on_wheel(e, 1))  # Linux
        self.pad.bind("<Button-5>", lambda e: self.on_wheel(e, -1))
        for key, d in {"Left": (-1, 0), "Right": (1, 0), "Up": (0, 1), "Down": (0, -1)}.items():
            root.bind("<%s>" % key, lambda e, d=d: self.on_key(e, *d))
        root.bind("<Escape>", lambda e: self.stop())
        root.bind("<space>", lambda e: self.stop())
        root.bind("<FocusOut>", lambda e: self.release())
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.worker.start()
        self.tick()

    def _choice(self, parent, row, label, values, default):
        var = self.tk.StringVar(value=default)
        self.ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w")
        self.ttk.Combobox(parent, textvariable=var, values=values, width=8,
                          state="readonly").grid(row=row, column=1, pady=2)
        return var

    def _entry(self, parent, row, label, default=""):
        var = self.tk.StringVar(value=default)
        self.ttk.Label(parent, text=label, width=12).grid(row=row, column=0, sticky="w")
        self.ttk.Entry(parent, textvariable=var, width=12).grid(row=row, column=1, pady=2)
        return var

    def _draw_knob(self, fx, fy):
        c, r = self.PAD / 2, 14
        x, y = c + fx * (c - r), c - fy * (c - r)
        self.pad.coords(self.knob, x - r, y - r, x + r, y + r)

    def _signs(self):
        return (-1 if self.flip_x.get() else 1), (-1 if self.flip_y.get() else 1)

    # -- mouse / keyboard --------------------------------------------------
    def on_drag(self, e):
        self.pad.focus_set()
        c = self.PAD / 2
        fx, fy = (e.x - c) / c, (c - e.y) / c
        size = (fx * fx + fy * fy) ** 0.5
        if size > 1:
            fx, fy = fx / size, fy / size
        self.drag = (fx, fy)
        self._draw_knob(fx, fy)

    def release(self):
        if self.drag is not None:
            self.drag = None
            self.worker.jog(0.0, 0.0)
        self._draw_knob(0, 0)

    def _nudge(self, dx, dy):
        if self.drag is None and self.worker.jobs.empty():
            sx, sy = self._signs()
            mm = float(self.step.get()) / 1000
            self.worker.jobs.put(
                lambda s: s.move_by(dx * sx * mm, dy * sy * mm, wait=False))

    def on_wheel(self, e, direction):
        self._nudge(*((direction, 0) if e.state & 1 else (0, direction)))

    def on_key(self, e, dx, dy):
        # arrows inside a text box, list or menu keep their normal meaning
        if e.widget.winfo_class() in ("TEntry", "TCombobox", "Listbox"):
            return
        self._nudge(dx, dy)

    def stop(self):
        self.drag = None
        self._draw_knob(0, 0)
        self.worker.halt()
        self.msg.set("Stopped")

    # -- buttons in the window ---------------------------------------------
    def _numbers(self, *fields):
        try:
            return [float(f.get()) for f in fields]
        except ValueError:
            self.msg.set("Please enter numbers")

    def go_to(self):
        xy = self._numbers(self.gx, self.gy)
        if xy:
            self.worker.jobs.put(lambda s: s.move_to(*xy, wait=False))

    def remember(self):
        self.saved.append(self.worker.pos)
        self.listbox.insert("end", "%d:  %.4f, %.4f" % (len(self.saved), *self.worker.pos))

    def recall(self):
        picked = self.listbox.curselection()
        if picked:
            xy = self.saved[picked[0]]
            self.worker.jobs.put(lambda s: s.move_to(*xy, wait=False))

    def apply_keys(self):
        v = self._numbers(self.slow, self.fast)
        if v:
            def job(s):
                got = s.configure_buttons(*v)
                self.worker.messages.put("Buttons set. X slow/fast %g/%g, Y %g/%g mm/s"
                                         % (*got["x"], *got["y"]))
            self.worker.jobs.put(job)

    def save_keys(self):
        if self.box.askyesno("Save permanently", "This stores ALL current controller "
                             "settings, not only the buttons. Continue?"):
            def job(s):
                s.save_to_controller()
                self.worker.messages.put("Saved in the controller")
            self.worker.jobs.put(job)

    # -- loop --------------------------------------------------------------
    def tick(self):
        if self.drag is not None:
            top, (sx, sy) = float(self.max_speed.get()), self._signs()
            fx, fy = self.drag
            size = (fx * fx + fy * fy) ** 0.5  # squared response: fine near the centre
            if size < 0.06:
                size = 0
            self.worker.jog(fx * size * top * sx, fy * size * top * sy)
        self.pos_text.set("X %9.4f  Y %9.4f mm" % self.worker.pos)
        while not self.worker.messages.empty():
            self.msg.set(self.worker.messages.get_nowait())
        self.root.after(40, self.tick)

    def close(self):
        self.worker.quit_event.set()
        self.worker.join(3)
        try:
            self.stage.close()
        finally:
            self.root.destroy()


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------
def main():
    p = argparse.ArgumentParser(description="Marzhauser TANGO XY stage control")
    p.add_argument("action", nargs="?", default="gui",
                   choices=["gui", "list", "info", "buttons"])
    p.add_argument("--port", help="for example COM5")
    p.add_argument("--range", type=float, default=5.0, metavar="MM",
                   help="PC moves stay within +/- this distance of the start (default 5)")
    p.add_argument("--slow", type=float, default=0.2, help="F4 speed, mm/s")
    p.add_argument("--fast", type=float, default=5.0, help="F1 speed, mm/s")
    p.add_argument("--save", action="store_true", help="store settings permanently")
    p.add_argument("--simulate", action="store_true", help="no hardware needed")
    a = p.parse_args()

    if a.action == "list" or not (a.port or a.simulate):
        for port in list_ports():
            if port.name.startswith("COM"):  # the others are USB devices
                print(port.name, "-", port.description, "-", port.hardware_id)
        if a.action != "list":
            sys.exit("\nChoose the TANGO port from the list and add: --port COMx")
        return

    stage = TangoStage(a.port, a.range, a.simulate)
    if a.action == "gui":
        import tkinter as tk
        root = tk.Tk()
        App(root, stage)
        root.mainloop()
        return
    with stage:
        if a.action == "info":
            print("Controller:   ", stage.version)
            print("Position (mm):", stage.position())
            print("Status X,Y:   ", stage.status())
            print("Joystick:     ", stage.query("?joy"), "(2 = on, 0 = off)")
            print("Button mode:  ", stage.query("?keymode"), "(0 = normal, 1/2 = speeds)")
            print("Button speeds:", stage.button_speeds(), "(slow, fast) mm/s")
        else:
            print("Buttons set, (slow, fast) mm/s:", stage.configure_buttons(a.slow, a.fast))
            if a.save:
                stage.save_to_controller()
                print("Saved permanently")


if __name__ == "__main__":
    main()
