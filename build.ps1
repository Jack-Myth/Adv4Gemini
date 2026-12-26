param(
    [string]$Feather = "",
    [string]$Pack = "",
    [switch]$UseTempAssets,
    [string]$ExtraPackArgs = ""
)
$ErrorActionPreference = "Stop"

function Resolve-Feather {
    param([string]$Spec)
    if ([string]::IsNullOrWhiteSpace($Spec)) {
        $cmd = Get-Command feather -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd) {
            return @{
                Exe = $cmd.Source
                Dir = Split-Path -Parent $cmd.Source
            }
        }
        $fallbacks = @(
            (Join-Path $PSScriptRoot "..\ProjectFeather\dist\release"),
            (Join-Path $PSScriptRoot "..\..\ProjectFeather\dist\release")
        )
        foreach ($dir in $fallbacks) {
            $exe = Join-Path $dir "feather.exe"
            if (Test-Path -LiteralPath $exe -PathType Leaf) {
                $resolvedDir = (Resolve-Path -LiteralPath $dir).Path
                return @{
                    Exe = Join-Path $resolvedDir "feather.exe"
                    Dir = $resolvedDir
                }
            }
        }
        throw "Could not find 'feather' in PATH or fallback ProjectFeather directories. Add feather to PATH or pass -Feather."
    }

    if (Test-Path -LiteralPath $Spec -PathType Container) {
        $resolvedDir = (Resolve-Path -LiteralPath $Spec).Path
        $exe = Join-Path $resolvedDir "feather.exe"
        if (!(Test-Path -LiteralPath $exe -PathType Leaf)) {
            throw "feather.exe not found in directory: $resolvedDir"
        }
        return @{
            Exe = $exe
            Dir = $resolvedDir
        }
    }

    $cmd = Get-Command $Spec -CommandType Application -ErrorAction Stop | Select-Object -First 1
    return @{
        Exe = $cmd.Source
        Dir = Split-Path -Parent $cmd.Source
    }
}

function Resolve-Pack {
    param([string]$Spec)
    if ([string]::IsNullOrWhiteSpace($Spec)) {
        $cmd = Get-Command featherpack -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd) { return $cmd.Source }
        $fallback = Join-Path $PSScriptRoot "..\FeatherPack\out\featherpack.exe"
        if (Test-Path -LiteralPath $fallback -PathType Leaf) {
            return (Resolve-Path -LiteralPath $fallback).Path
        }
        throw "Could not find 'featherpack' in PATH or '$fallback'. Add featherpack to PATH or pass -Pack."
    }

    if (Test-Path -LiteralPath $Spec -PathType Container) {
        $exe = Join-Path (Resolve-Path -LiteralPath $Spec).Path "featherpack.exe"
        if (!(Test-Path -LiteralPath $exe -PathType Leaf)) {
            throw "featherpack.exe not found in directory: $Spec"
        }
        return $exe
    }

    return (Get-Command $Spec -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
}

$featherInfo = Resolve-Feather $Feather
$packExe = Resolve-Pack $Pack

Push-Location $PSScriptRoot
try {
    & $featherInfo.Exe run Tests.fe
    if ($LASTEXITCODE) { throw "Feather tests failed" }
    & $featherInfo.Exe run ClimbTests.fe
    if ($LASTEXITCODE) { throw "Climb checks failed" }
    & $featherInfo.Exe run ExpansionTests.fe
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
    if ($ExtraPackArgs -ne "") { $assetArgs += @($ExtraPackArgs.Split(" ")) }
    & $packExe build . --modules (Join-Path $featherInfo.Dir "modules") @assetArgs
    if ($LASTEXITCODE) { throw "FeatherPack failed" }
    Copy-Item -LiteralPath (Join-Path $featherInfo.Dir "license.txt") -Destination dist/license.txt
} finally {
    Pop-Location
}
