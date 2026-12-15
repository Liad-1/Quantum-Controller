"""
The committed ui_*.py files must match their Qt Designer .ui files
(regenerate with `python tools/build_ui.py`).
"""

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("build_ui", ROOT / "tools" / "build_ui.py")
build_ui = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_ui)

SAMPLE_UI = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>Sample</class>
 <widget class="QWidget" name="Sample">
  <layout class="QVBoxLayout" name="layout">
   <item>
    <widget class="QPushButton" name="button">
     <property name="text"><string>Run</string></property>
    </widget>
   </item>
  </layout>
 </widget>
</ui>
"""


def test_committed_ui_files_are_up_to_date():
    problems = build_ui.stale_files()
    assert not problems, ("Run `python tools/build_ui.py`:\n"
                          + "\n".join(reason for _, reason in problems))


def test_check_detects_missing_stale_and_orphaned(tmp_path):
    (tmp_path / "sample.ui").write_text(SAMPLE_UI, encoding="utf-8")
    assert [r for _, r in build_ui.stale_files(tmp_path)] == ["ui_sample.py is missing"]

    build_ui.build(tmp_path)
    assert build_ui.stale_files(tmp_path) == []

    (tmp_path / "sample.ui").write_text(SAMPLE_UI.replace("Run", "Stop"), encoding="utf-8")
    assert [r for _, r in build_ui.stale_files(tmp_path)] == ["ui_sample.py is out of date"]

    (tmp_path / "sample.ui").unlink()
    assert [r for _, r in build_ui.stale_files(tmp_path)] == ["ui_sample.py has no .ui file"]


def test_generated_class_builds_a_widget(tmp_path, qtbot):
    (tmp_path / "sample.ui").write_text(SAMPLE_UI, encoding="utf-8")
    build_ui.build(tmp_path)
    spec = importlib.util.spec_from_file_location("ui_sample", tmp_path / "ui_sample.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    from PySide6.QtWidgets import QWidget
    widget = QWidget()
    qtbot.addWidget(widget)
    ui = module.Ui_Sample()
    ui.setupUi(widget)
    assert ui.button.text() == "Run"
