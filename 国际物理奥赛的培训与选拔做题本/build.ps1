$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    1..2 | ForEach-Object {
        & xelatex -interaction=nonstopmode -halt-on-error main.tex
        if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX compilation failed. See main.log.' }
    }
} finally { Pop-Location }
