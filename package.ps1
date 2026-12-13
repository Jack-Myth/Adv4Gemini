param(
    [string]$Feather = "$PSScriptRoot\..\..\ProjectFeather\dist\release",
    [string]$Pack = "$PSScriptRoot\..\FeatherPack\out\featherpack.exe",
    [string]$FFmpeg = 'ffmpeg',
    [string]$ExtraPackArgs = '',
    [ValidateRange(0.01, 1.0)][double]$Distance = 1.0,
    [ValidateRange(1, 9)][int]$Effort = 8
)
$ErrorActionPreference = 'Stop'
$stage = Join-Path $PSScriptRoot 'tmp_assets'
$owned = $false
Push-Location $PSScriptRoot
try {
    $encoder = (Get-Command $FFmpeg -CommandType Application -ErrorAction Stop).Source
    $quality = $Distance.ToString([Globalization.CultureInfo]::InvariantCulture)
    if (Test-Path -LiteralPath $stage) { throw "Refusing to overwrite existing directory: $stage" }
    New-Item -ItemType Directory -Path $stage | Out-Null
    $owned = $true
    Get-ChildItem -LiteralPath assets -Force | Copy-Item -Destination $stage -Recurse -Force
    # External map previews can leave player saves alongside the level files.
    Get-ChildItem -LiteralPath $stage -File -Recurse -Filter '*.save.json' | Remove-Item

    $before = 0
    $after = 0
    $images = @(Get-ChildItem -LiteralPath $stage -File -Recurse -Filter '*.jxl')
    foreach ($image in $images) {
        $candidate = $image.FullName + '.encoded.jxl'
        $size = $image.Length
        & $encoder -hide_banner -loglevel error -nostdin -n -i $image.FullName -map 0:v:0 -frames:v 1 `
            -c:v libjxl -distance $quality -effort $Effort -f image2 -update 1 $candidate
        if ($LASTEXITCODE) { throw "JXL encoding failed: $($image.FullName)" }
        $encoded = (Get-Item -LiteralPath $candidate).Length
        if (!$encoded) { throw "Empty JXL output: $candidate" }
        # Small pixel-art textures can be smaller in lossless modular mode.
        if ($encoded -lt $size) {
            Move-Item -LiteralPath $candidate -Destination $image.FullName -Force
            $result = $encoded
        } else {
            Remove-Item -LiteralPath $candidate
            $result = $size
        }
        $before += $size
        $after += $result
        Write-Host "$($image.Name): $size -> $result bytes"
    }
    Write-Host "JPEG XL ($($images.Count) images): $before -> $after bytes"

    & .\build.ps1 -Feather $Feather -Pack $Pack -UseTempAssets -ExtraPackArgs $ExtraPackArgs
    Compress-Archive -LiteralPath 'dist\Gemini.exe','dist\license.txt' -Force `
        -DestinationPath 'dist\Gemini-Windows-x64.zip'
} finally {
    try {
        if ($owned -and (Test-Path -LiteralPath $stage)) {
            $dir = Get-Item -LiteralPath $stage -Force
            if ($dir.FullName -eq $stage -and !($dir.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                Remove-Item -LiteralPath $stage -Recurse -Force
            }
        }
    } finally { Pop-Location }
}
