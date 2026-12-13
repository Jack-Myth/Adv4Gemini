@echo off
setlocal
cd /d "%~dp0"
if not exist ".work" mkdir ".work"
> ".work\tower.json" echo {"world":"../assets/world.json","start":["windspire",112,268]}
if errorlevel 1 exit /b 1
"dist\Gemini.exe" --map "%CD%\.work\tower.json"
