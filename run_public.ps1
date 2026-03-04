$root = 'C:\Users\zy1\Desktop\code\codextest'
$cf = 'C:\Users\zy1\AppData\Local\Microsoft\WinGet\Packages\Cloudflare.cloudflared_Microsoft.Winget.Source_8wekyb3d8bbwe\cloudflared.exe'
$apiOut = Join-Path $root 'uvicorn.out.log'
$apiErr = Join-Path $root 'uvicorn.err.log'
$cfLog = Join-Path $root 'cloudflared.log'

$api = Start-Process -FilePath python -ArgumentList '-m','uvicorn','app.main:app','--host','127.0.0.1','--port','8000' -WorkingDirectory $root -RedirectStandardOutput $apiOut -RedirectStandardError $apiErr -PassThru
Start-Sleep -Seconds 8

$healthOk = $false
try {
  $h = Invoke-RestMethod -Uri 'http://127.0.0.1:8000/health' -Method Get -TimeoutSec 6
  if ($h.status -eq 'ok') { $healthOk = $true }
} catch {}

$cfProc = Start-Process -FilePath $cf -ArgumentList 'tunnel','--url','http://127.0.0.1:8000','--no-autoupdate','--logfile',$cfLog,'--loglevel','info' -WorkingDirectory $root -PassThru
$url = $null
for ($i=0; $i -lt 40; $i++) {
  Start-Sleep -Seconds 1
  if (Test-Path $cfLog) {
    $content = Get-Content $cfLog -Raw
    $m = [regex]::Match($content, 'https://[-a-z0-9]+\.trycloudflare\.com')
    if ($m.Success) { $url = $m.Value; break }
  }
}

Set-Content (Join-Path $root 'run.pids') "uvicorn=$($api.Id)`ncloudflared=$($cfProc.Id)"
Write-Output "health_ok=$healthOk"
Write-Output "uvicorn_pid=$($api.Id)"
Write-Output "cloudflared_pid=$($cfProc.Id)"
Write-Output "public_url=$url"
