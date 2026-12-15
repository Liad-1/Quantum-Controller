"""
Compile the Qt Designer layouts in app/gui/ui/ to Python.

Every app/gui/ui/<name>.ui becomes app/gui/ui/ui_<name>.py (class Ui_<Object>,
used as `self.ui = Ui_X(); self.ui.setupUi(self)`). The generated files are
committed, so the lab PC runs the app without a build step.

    python tools/build_ui.py           # (re)generate every ui_*.py
    python tools/build_ui.py --check   # only report stale / missing ones (exit 1)

Edit the .ui files in Qt Designer (`pyside6-designer`), never the ui_*.py
files: they are overwritten. tests/gui/test_ui_files.py fails if a ui_*.py
does not match its .ui, so run this after every layout change.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI_DIR = ROOT / "app" / "gui" / "ui"


def find_uic():
    """pyside6-uic from the running Python's environment, else from PATH."""
    scripts = Path(sys.executable).parent
    for name in ("pyside6-uic.exe", "pyside6-uic"):
        if (scripts / name).is_file():
            return str(scripts / name)
    found = shutil.which("pyside6-uic")
    if found is None:
        raise FileNotFoundError("pyside6-uic not found: pip install PySide6")
    return found


def target(ui_file):
    return ui_file.with_name(f"ui_{ui_file.stem}.py")


def compile_ui(ui_file, uic=None):
    """The Python code for one .ui file, with \\n line endings."""
    result = subprocess.run([uic or find_uic(), str(ui_file)],
                            capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"pyside6-uic failed on {ui_file.name}:\n{result.stderr}")
    return result.stdout.replace("\r\n", "\n")


def stale_files(ui_dir=UI_DIR):
    """[(ui_file, reason)] for every ui_*.py that is missing, out of date, or orphaned."""
    uic = find_uic()
    problems = []
    ui_files = sorted(ui_dir.glob("*.ui"))
    for ui_file in ui_files:
        py_file = target(ui_file)
        if not py_file.is_file():
            problems.append((ui_file, f"{py_file.name} is missing"))
        elif py_file.read_text(encoding="utf-8").replace("\r\n", "\n") != compile_ui(ui_file, uic):
            problems.append((ui_file, f"{py_file.name} is out of date"))
    expected = {target(f).name for f in ui_files}
    for py_file in sorted(ui_dir.glob("ui_*.py")):
        if py_file.name not in expected:
            problems.append((py_file, f"{py_file.name} has no .ui file"))
    return problems


def build(ui_dir=UI_DIR):
    uic = find_uic()
    for ui_file in sorted(ui_dir.glob("*.ui")):
        py_file = target(ui_file)
        py_file.write_text(compile_ui(ui_file, uic), encoding="utf-8", newline="\n")
        print(f"{ui_file.name} -> {py_file.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("--check", action="store_true",
                        help="only check that every ui_*.py is up to date")
    args = parser.parse_args()
    if args.check:
        problems = stale_files()
        for _, reason in problems:
            print(reason)
        sys.exit(1 if problems else 0)
    build()


if __name__ == "__main__":
    main()
