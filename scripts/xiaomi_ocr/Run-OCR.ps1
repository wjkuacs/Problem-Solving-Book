param(
    [Parameter(Mandatory=$true)][string]$Pdf,
    [Parameter(Mandatory=$true)][string]$Pages,
    [Parameter(Mandatory=$true)][string]$Output,
    [ValidateSet('region','page')][string]$Mode = 'region',
    [ValidateSet('vulkan','cuda')][string]$Backend = 'vulkan',
    [int]$Port = 11434
)
$ErrorActionPreference = 'Stop'
$ocrPython = 'C:\Users\UserName\AppData\Local\Programs\Python\Python312\python.exe'
& $ocrPython -u (Join-Path $PSScriptRoot 'start_gpu_ocr.py') --backend $Backend --port $Port
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $ocrPython -u (Join-Path $PSScriptRoot 'ocr_pipeline.py') --pdf $Pdf --pages $Pages --output $Output --mode $Mode --port $Port
exit $LASTEXITCODE
