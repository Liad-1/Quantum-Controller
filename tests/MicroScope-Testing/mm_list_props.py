"""Start Micro-Manager headless (no GUI), load a config file and list all device properties.

Usage:
    python mm_list_props.py                  (uses LabMicroScope.cfg)
    python mm_list_props.py MyScope.cfg
    python mm_list_props.py MyScope.cfg --mm-path "C:\\Program Files\\Micro-Manager-2.0"

Requires:  pip install pymmcore-plus
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from app.hardware.microscope import DEFAULT_CONFIG, find_mm, start_mm  # noqa: E402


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
