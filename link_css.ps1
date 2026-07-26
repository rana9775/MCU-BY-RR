$path = "C:\Users\ranar\.gemini\antigravity-ide\scratch\MCU-BY-RR\index.html"
$content = [System.IO.File]::ReadAllText($path)
if ($content -notlike "*href=`"style.css`"*") {
    $content = $content -replace '</head>', '<link rel="stylesheet" href="style.css"></head>'
    [System.IO.File]::WriteAllText($path, $content)
    Write-Host "Successfully linked style.css to MCU-BY-RR/index.html"
} else {
    Write-Host "Already linked"
}
