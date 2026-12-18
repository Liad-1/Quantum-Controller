"""
What this PC must have before the app starts, checked by main.py before any
window opens: the NI-DAQmx driver, for the myDAQ (installed from ni.com; it
can't come with the app).

    missing_requirements()   # [] if nothing is missing, else one message each
"""

from nidaqmx.errors import DaqNotFoundError
from nidaqmx.system import System


def missing_requirements() -> list[str]:
    """One message for each thing this PC lacks, saying how to fix it ([] if none)."""
    return [problem for problem in (_nidaqmx_problem(),) if problem]


def _nidaqmx_problem() -> str | None:
    try:
        System.local().driver_version  # reading it loads the driver
    except DaqNotFoundError:
        return ("The NI-DAQmx driver is not installed (the myDAQ needs it). "
                "Install NI-DAQmx from ni.com, then start the app again.")
    except Exception as err:
        return f"The NI-DAQmx driver is installed but does not work: {err}"
    return None
