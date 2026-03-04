$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$pidFile = Join-Path $root 'run.pids'
if (-not (Test-Path $pidFile)) {
  Write-Output 'No run.pids found'
  exit 0
}
$content = Get-Content $pidFile
foreach ($line in $content) {
  if ($line -match '^(?<name>[^=]+)=(?<id>\d+)$') {
    $name = $Matches['name']
    $id = [int]$Matches['id']
    try {
      Stop-Process -Id $id -Force -ErrorAction Stop
      Write-Output "Stopped $name ($id)"
    } catch {
      Write-Output "Process $name ($id) not running"
    }
  }
}
Remove-Item $pidFile -Force
