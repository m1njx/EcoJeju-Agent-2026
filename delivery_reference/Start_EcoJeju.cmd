@echo off
setlocal
set "ERRORLEVEL="
call "%~dp0windows_launch.cmd" %*
set "ECOJEJU_EXIT=%ERRORLEVEL%"
if "%ECOJEJU_EXIT%"=="130" exit /b 130
if not "%ECOJEJU_EXIT%"=="0" echo EcoJeju failed with exit code %ECOJEJU_EXIT%. 1>&2
exit /b %ECOJEJU_EXIT%
