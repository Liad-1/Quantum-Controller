# -*- mode: python -*-
"""
PyInstaller build of the app, without a console (errors go to the log, see
app/settings.py).

    quantum-venv/Scripts/python -m pip install -r requirements.txt  # includes pyinstaller==6.22.3
    quantum-venv/Scripts/python -m PyInstaller --noconfirm tools/QuantumController.spec

The app is written to dist/QuantumController/: QuantumController.exe and the
_internal folder it needs. It is a folder rather than a single exe because a
single exe unpacks about 250 MB at every start, which took 13 s instead of 3.5 s.

.github/workflows/build-exe.yml runs this on the lab PC for every new master
commit. Keep the PyInstaller version above the same as PYINSTALLER_VERSION there
and in requirements.txt.
"""

from pathlib import Path

from PyInstaller.utils.hooks import (collect_data_files, collect_delvewheel_libs_directory,
                                     collect_dynamic_libs, copy_metadata)

ROOT = Path(SPECPATH).parent  # noqa: F821 (SPECPATH is set by PyInstaller)

# Paths inside the exe mirror the source tree, as the app finds these files
# next to its modules (Path(__file__)...).
datas = [(str(ROOT / 'app' / 'gui' / 'assets'), 'app/gui/assets')]

# Package metadata (*.dist-info) of everything the app installs: some packages
# read their own version at import (importlib.metadata.version("nitypes")).
for line in (ROOT / 'requirements-app.txt').read_text(encoding='utf-8').splitlines():
    name = line.split('#')[0].split('==')[0].strip()
    if name:
        datas += copy_metadata(name, recursive=True)

# Micro-Manager adapters (MM_PATH in app/config.py). The DLLs go in as
# binaries so the libraries they need are collected too.
MM_DIR = ROOT / 'drivers' / 'micromanager'
binaries = [(str(f), 'drivers/micromanager') for f in MM_DIR.glob('*.dll')]
datas += [(str(f), 'drivers/micromanager') for f in MM_DIR.iterdir()
          if f.is_file() and f.suffix.lower() != '.dll']

# Swabian Time Tagger: PyInstaller finds the module, but not what it loads at
# run time: the FPGA firmware (searched for next to the package), its own DLLs,
# and the VC runtime that delvewheel put in site-packages/swabian_timetagger.libs.
datas += collect_data_files('Swabian.TimeTagger', includes=['firmware/*.bit'])
binaries += collect_dynamic_libs('Swabian.TimeTagger')
datas, binaries = collect_delvewheel_libs_directory(
    'Swabian.TimeTagger', libdir_name='swabian_timetagger.libs', datas=datas, binaries=binaries)

# The controls copied from pymmcore-widgets (app/gui/microscope/mm_widgets):
# their icons, and the licenses that must go with them.
MM_WIDGETS = ROOT / 'app' / 'gui' / 'microscope' / 'mm_widgets'
datas += [(str(MM_WIDGETS / 'icons'), 'app/gui/microscope/mm_widgets/icons'),
          (str(MM_WIDGETS / 'LICENSE'), 'app/gui/microscope/mm_widgets')]

a = Analysis(  # noqa: F821
    [str(ROOT / 'main.py')],
    pathex=[str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=['Swabian.TimeTagger'],
    excludes=[
        'tensorstore',  # about 60 MB, pulled in by pymmcore-plus but never loaded by the app
        'tkinter',      # matplotlib draws with Qt
        # pylablib's own GUI tools, not used: PyInstaller refuses two versions of Qt
        'PyQt5', 'PySide2', 'pyqtgraph',
        # over 100 MB; app/hardware/flipper.py loads pylablib without them
        'numba', 'llvmlite',
    ],
    noarchive=False,
)
pyz = PYZ(a.pure)  # noqa: F821

exe = EXE(  # noqa: F821
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,  # they go next to the exe, in COLLECT below
    name='QuantumController',
    icon=str(ROOT / 'app' / 'gui' / 'assets' / 'logo.ico'),
    console=False,
    upx=False,  # UPX can break Qt's DLLs
    debug=False,
    strip=False,
)
coll = COLLECT(exe, a.binaries, a.datas, name='QuantumController', upx=False)  # noqa: F821
