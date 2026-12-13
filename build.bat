@echo off
cd /d "%~dp0"
where python >nul 2>nul && (python build.py) || (py build.py)
echo.
echo Done. Now open index.html in Chrome to test.
pause
