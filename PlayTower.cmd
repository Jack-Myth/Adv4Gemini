@echo off
setlocal
cd /d "%~dp0"
if not exist ".work" mkdir ".work"
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $map=Get-Content -Raw -Encoding UTF8 -LiteralPath 'assets/world.json' | ConvertFrom-Json; $map.start=@('windspire',112,268); $json=ConvertTo-Json -InputObject $map -Depth 32 -Compress; [IO.File]::WriteAllText([IO.Path]::GetFullPath('.work\tower.json'),$json,[Text.UTF8Encoding]::new($false))"
if errorlevel 1 exit /b 1
"dist\Gemini.exe" --map "%CD%\.work\tower.json"
