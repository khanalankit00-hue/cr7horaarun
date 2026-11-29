@echo off
cd /d "%~dp0"
where python >nul 2>nul && (python build.py) || (py build.py)
echo.
echo Done. Now open CR7_Horaa_RUNS.html in Chrome to test.
pause
