@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0"
set "V=.venv\Scripts\python.exe"
if not exist "%V%" goto :setup
"%V%" -c "import streamlit,pandas,pyarrow,plotly,xlsxwriter" >nul 2>&1
if not errorlevel 1 goto :launch
:setup
call Setup.bat fromstart
if errorlevel 1 exit /b 1
:launch
echo Open http://localhost:8501 and keep this window open.
"%V%" -m streamlit run app\main.py --server.address localhost --server.port 8501
if errorlevel 1 pause
