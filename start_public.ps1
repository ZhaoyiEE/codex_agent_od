$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$cf = 'C:\Users\zy1\AppData\Local\Microsoft\WinGet\Packages\Cloudflare.cloudflared_Microsoft.Winget.Source_8wekyb3d8bbwe\cloudflared.exe'
if (-not (Test-Path $cf)) {
  Write-Error "cloudflared not found: $cf"
  exit 1
}
$apiOut = Join-Path $root 'uvicorn.out.log'
$apiErr = Join-Path $root 'uvicorn.err.log'
$cfLog = Join-Path $root 'cloudflared.log'
$api = Start-Process -FilePath python -ArgumentList '-m','uvicorn','app.main:app','--host','127.0.0.1','--port','8000' -WorkingDirectory $root -RedirectStandardOutput $apiOut -RedirectStandardError $apiErr -PassThru
Start-Sleep -Seconds 5
$cfProc = Start-Process -FilePath $cf -ArgumentList 'tunnel','--url','http://127.0.0.1:8000','--no-autoupdate','--logfile',$cfLog,'--loglevel','info' -WorkingDirectory $root -PassThru
$url = $null
for ($i=0; $i -lt 50; $i++) {
  Start-Sleep -Seconds 1
  if (Test-Path $cfLog) {
    $content = Get-Content $cfLog -Raw
    $m = [regex]::Matches($content, 'https://[-a-z0-9]+\.trycloudflare\.com')
    if ($m.Count -gt 0) { $url = $m[$m.Count - 1].Value; break }
  }
}
Set-Content (Join-Path $root 'run.pids') "uvicorn=$($api.Id)`ncloudflared=$($cfProc.Id)"
Write-Output "Public URL: $url"
Write-Output "PID file: run.pids"
