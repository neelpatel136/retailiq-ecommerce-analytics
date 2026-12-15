@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || goto :location
if not exist "app\main.py" goto :location
if not exist "requirements.txt" goto :location
set "PYLAUNCHER_ALLOW_INSTALL="
set "PYLAUNCHER_ALWAYS_INSTALL="
set "FOUND="
set "V=.venv\Scripts\python.exe"
set "CHECK=import sys,struct;sys.exit(0 if sys.version_info[:2] in [(3,11),(3,12),(3,13)] and struct.calcsize('P')==8 else 1)"
echo Looking for 64-bit Python 3.12, 3.13 or 3.11...
if exist "%V%" (
  "%V%" -c "%CHECK%" >nul 2>&1
  if not errorlevel 1 goto :packages
  echo The existing .venv cannot run. Close the app, rename .venv to .venv-old and retry.
  goto :failed
)
for %%N in (312 313 311) do (
  if exist "%LocalAppData%\Programs\Python\Python%%N\python.exe" call :probe "%LocalAppData%\Programs\Python\Python%%N\python.exe"
  if defined FOUND goto :packages
  if exist "%ProgramFiles%\Python%%N\python.exe" call :probe "%ProgramFiles%\Python%%N\python.exe"
  if defined FOUND goto :packages
)
for %%N in (3.12 3.13 3.11) do (
  py -%%N -c "%CHECK%" >nul 2>&1
  if not errorlevel 1 (
    py -%%N -m venv .venv
    if errorlevel 1 goto :venvfail
    goto :packages
  )
)
python -c "%CHECK%" >nul 2>&1
if not errorlevel 1 (
  python -m venv .venv
  if errorlevel 1 goto :venvfail
  goto :packages
)
echo No compatible 64-bit Python detected.
echo RetailIQ can download a private Python 3.12 in this folder.
echo Your existing Python installations and system PATH will stay unchanged.
if not exist "tools\uv.exe" goto :manual
choice /c YN /n /m "Download Python with the bundled uv tool and install project packages? [Y/N] "
if errorlevel 2 goto :manual
if not errorlevel 1 goto :manual
set "UV_PYTHON_INSTALL_DIR=%CD%\.retailiq-python"
"tools\uv.exe" --no-config venv --managed-python --python 3.12 --seed .venv
if errorlevel 1 goto :manual
goto :packages
:manual
echo To use the offline dashboard, open RetailIQ-Quickview.html.
echo To run the full dashboard, you can also install Python manually.
echo Install Python 3.12 for Windows using the 64-bit installer.
echo https://www.python.org/downloads/release/python-31210/
echo Choose Add python.exe to PATH, install, then reopen Setup.bat.
echo Your other versions of Python can stay installed.
goto :failed
:probe
"%~1" -c "%CHECK%" >nul 2>&1
if errorlevel 1 exit /b 1
"%~1" -m venv .venv
if errorlevel 1 exit /b 1
set "FOUND=yes"
exit /b 0
:packages
"%V%" --version
echo Installing RetailIQ dependencies. Internet access is required.
"%V%" -m pip install -r requirements.txt
if errorlevel 1 goto :pipfail
"%V%" -c "import pandas, streamlit, plotly, pyarrow, sklearn, xlsxwriter"
if errorlevel 1 goto :pipfail
echo Setup finished. Double-click Start.bat to open RetailIQ.
if /i not "%~1"=="fromstart" pause
exit /b 0
:location
echo Extract the entire project ZIP first. The folder must contain app and requirements.txt.
goto :failed
:venvfail
echo Could not create .venv. Try a writable project folder such as Documents\retailiq.
goto :failed
:pipfail
echo Python was found. A package failed. Check the first installation error above.
:failed
pause
exit /b 1
