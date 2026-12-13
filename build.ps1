param(
    [string]$Feather = "$PSScriptRoot\..\..\ProjectFeather\dist\release",
    [string]$Pack = "$PSScriptRoot\..\FeatherPack\out\featherpack.exe"
)
$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
try {
    & "$Feather\feather.exe" run Tests.fe
    if ($LASTEXITCODE) { throw "Feather tests failed" }
    & "$Feather\feather.exe" run ClimbTests.fe
    if ($LASTEXITCODE) { throw "Climb checks failed" }
    & "$Feather\feather.exe" run ExpansionTests.fe
    if ($LASTEXITCODE) { throw "Expansion checks failed" }
    & $Pack build . --modules "$Feather\modules"
    if ($LASTEXITCODE) { throw "FeatherPack failed" }
    Copy-Item -LiteralPath "$Feather\license.txt" -Destination dist/license.txt
} finally {
    Pop-Location
}
