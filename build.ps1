param(
    [string]$Feather = "$PSScriptRoot\..\..\ProjectFeather\dist\release",
    [string]$Pack = "$PSScriptRoot\..\FeatherPack\out\featherpack.exe",
    [switch]$UseTempAssets,
    [string]$ExtraPackArgs=""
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
    $assetArgs = @()
    if ($UseTempAssets) {
        $project = Get-Content -LiteralPath project.json -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($project.assets -notcontains 'assets') { throw 'Missing assets entry in project.json' }
        $assetArgs = @('--clear-assets')
        foreach ($entry in $project.assets) {
            if ($entry -eq 'assets') { $entry = 'tmp_assets>assets' }
            $assetArgs += @('--add-asset', $entry)
        }
    }
    if($ExtraPackArgs -ne "") { $assetArgs += @($ExtraPackArgs.Split(" "))}
    & $Pack build . --modules "$Feather\modules" @assetArgs
    if ($LASTEXITCODE) { throw "FeatherPack failed" }
    Copy-Item -LiteralPath "$Feather\license.txt" -Destination dist/license.txt
} finally {
    Pop-Location
}
