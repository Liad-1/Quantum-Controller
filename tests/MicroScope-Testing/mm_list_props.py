"""Start Micro-Manager headless (no GUI), load a config file and list all device properties.

Usage:
    python mm_list_props.py                  (uses LabMicroScope.cfg)
    python mm_list_props.py MyScope.cfg
    python mm_list_props.py MyScope.cfg --mm-path "C:\\Program Files\\Micro-Manager-2.0"

Requires:  pip install pymmcore-plus
"""

import argparse
import os

from pymmcore_plus import CMMCorePlus, find_micromanager

DEFAULT_CONFIG = r"C:\Program Files\Micro-Manager-2.0\LabMicroScope.cfg"


def find_mm(mm_path: str | None = None) -> str:
    """Return the Micro-Manager install folder: mm_path if given, otherwise auto-detected."""
    path = mm_path or find_micromanager()
    if not path or not os.path.isdir(path):
        raise FileNotFoundError("Micro-Manager install not found; pass --mm-path.")
    return path


def start_mm(config: str, mm_path: str) -> CMMCorePlus:
    """Start a headless Micro-Manager core from mm_path and load the config file."""
    # Vendor SDK DLLs often live next to the adapters, so Windows must be able to find them.
    os.environ["PATH"] = mm_path + os.pathsep + os.environ.get("PATH", "")

    core = CMMCorePlus()
    core.setDeviceAdapterSearchPaths([mm_path])
    core.loadSystemConfiguration(os.path.abspath(config))
    return core


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("config", nargs="?", default=DEFAULT_CONFIG,
                        help=f"path to the Micro-Manager .cfg file (default: {DEFAULT_CONFIG})")
    parser.add_argument("--mm-path", help="Micro-Manager install folder (auto-detected if omitted)")
    args = parser.parse_args()

    mm_path = find_mm(args.mm_path)
    print(f"Micro-Manager: {mm_path}")
    print(f"Loading config: {args.config}\n")
    core = start_mm(args.config, mm_path)

    for dev in core.getLoadedDevices():
        print(f"=== {dev}  [{core.getDeviceType(dev)}]  {core.getDeviceDescription(dev)}")
        for prop in core.getDevicePropertyNames(dev):
            try:
                value = core.getProperty(dev, prop)
            except Exception as e:  # some properties fail to read on certain hardware
                value = f"<error: {e}>"
            flags = " (read-only)" if core.isPropertyReadOnly(dev, prop) else ""
            line = f"    {prop} = {value}{flags}"
            allowed = core.getAllowedPropertyValues(dev, prop)
            if allowed:
                line += f"   allowed: {list(allowed)}"
            print(line)
        print()

    core.unloadAllDevices()


if __name__ == "__main__":
    main()
