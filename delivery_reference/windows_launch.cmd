@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "CANDIDATE="
rem Explicit override is only an executable path, never an API key.
if defined ECOJEJU_PYTHON (
  call :validate "%ECOJEJU_PYTHON%"
  if not defined CANDIDATE (echo ECOJEJU_PYTHON must point to Python 3.12 x64 python.exe. & exit /b 1)
  goto run
)
set "VENV_PY=%LOCALAPPDATA%\EcoJeju\EJ\venv_candidate_b\Scripts\python.exe"
if exist "%VENV_PY%" call :validate "%VENV_PY%"
if defined CANDIDATE goto run
py -3.12 -X utf8 -I -S -c "import sys,struct;sys.exit(0 if sys.version_info[:2]==(3,12) and struct.calcsize('P')==8 else 1)" >nul 2>&1
if not errorlevel 1 goto use_launcher
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" call :validate "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if defined CANDIDATE goto run
if exist "%ProgramFiles%\Python312\python.exe" call :validate "%ProgramFiles%\Python312\python.exe"
if defined CANDIDATE goto run
for /f "delims=" %%P in ('where python.exe 2^>nul') do call :validate "%%~fP"
if defined CANDIDATE goto run
echo Python 3.12 x64 was not found. Install it, or set ECOJEJU_PYTHON to the full path of python.exe and retry.
exit /b 1
:use_launcher
py -3.12 -X utf8 -I -S "%~dp0launch_product.py" %*
exit /b %errorlevel%
:run
"%CANDIDATE%" -X utf8 -I -S "%~dp0launch_product.py" %*
exit /b %errorlevel%
:validate
if defined CANDIDATE exit /b 0
if not exist "%~1" exit /b 0
echo(%~1| findstr /i /c:"\WindowsApps\" >nul && exit /b 0
"%~1" -X utf8 -I -S -c "import sys,struct;sys.exit(0 if sys.version_info[:2]==(3,12) and struct.calcsize('P')==8 else 1)" >nul 2>&1
if not errorlevel 1 set "CANDIDATE=%~1"
exit /b 0
