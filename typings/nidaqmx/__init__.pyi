# Pylance stub: nidaqmx has no type hints and Pylance mis-infers them
# (false errors). Treat the whole package as Any.
from typing import Any

def __getattr__(name: str) -> Any: ...
