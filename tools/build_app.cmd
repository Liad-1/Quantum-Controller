@echo off
rem Builds the app and points the desktop shortcut at it: see build_app.ps1.
rem A .cmd runs where Windows' default policy blocks .ps1 scripts.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0build_app.ps1"
exit /b %ERRORLEVEL%
