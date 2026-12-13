@echo off
setlocal
set "level=%~dp0assets\world.json"
if not "%~1"=="" set "level=%~f1"
start "" "%~dp0dist\Gemini.exe" --map "%level%"
