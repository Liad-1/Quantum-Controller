# Micro-Manager drivers

The only parts of Micro-Manager the app needs, so it does not have to be
installed. `MM_PATH` and `MM_CONFIG` in `app/config.py` point here.

- `mmgr_dal_NikonTE2000.dll` - the microscope. Patched: its debug message
  `In OnStepSize`, printed to the console whenever the focus step size is
  read or set, is blanked (the string's first byte is set to 0). A new copy
  of the DLL prints it again; to patch that one, set the `I` of
  `In OnStepSize\n` to 0x00 (it occurs once).
- `mmgr_dal_SerialManager.dll` - the COM port
- `LabMicroScope.cfg` - the microscope's configuration; copy it from the lab PC
  (`C:\Program Files\Micro-Manager-2.0`)

The DLLs must have the same device interface version as `pymmcore`: 75, the
fourth number of `pymmcore==12.5.1.75.0` in the requirements. If that number
changes, replace them with the ones from a matching Micro-Manager build.

If the `.cfg` has `Device` lines that use another library, add its
`mmgr_dal_<library>.dll` too.
