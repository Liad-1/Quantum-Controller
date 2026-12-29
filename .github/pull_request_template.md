## What and why

<!-- What this changes and why. -->

## Checklist

<!-- Tick what applies; leave the rest. -->

- [ ] Edited a `.ui` file in Qt Designer: ran `python tools/build_ui.py` and committed the new `ui_*.py` (`tests/gui/test_ui_files.py` fails otherwise).
- [ ] Changed a package version: in `requirements-app.txt` (what the app needs) or `requirements.txt` (dev and test tools only), and the lab PC's venv (`CI_PYTHON`) updated to match.
- [ ] Changed the PyInstaller version: the same in `tools/QuantumController.spec` and in `PYINSTALLER_VERSION` in `.github/workflows/build-exe.yml`.
- [ ] Added a setting to `app/config.py` that users may change: also added it to `SETTINGS` in `app/settings.py`, so the installed app's `settings.toml` accepts it.
- [ ] The app needs a new data file, DLL or package at run time: added it to `tools/QuantumController.spec`.
- [ ] Lab PC ready for the gate: mioDAQ wired for the analog tests (AO0 → AI 6, AO1 → AI 7, AO GND → AI 14 and AI 15, no DIO wiring), and Quantum Controller closed.
