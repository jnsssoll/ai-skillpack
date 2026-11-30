# Live HTML 추가 기능 등록을 지운다.
& {
    $id = 'ea0719c8-595c-4e27-828b-6c8d30564857'
    $key = 'HKCU:\Software\Microsoft\Office\16.0\WEF\Developer'
    $dir = Join-Path $env:LOCALAPPDATA 'LiveHTML'
    if (Test-Path $key) { Remove-ItemProperty -Path $key -Name $id -ErrorAction SilentlyContinue }
    if (Test-Path $dir) { Remove-Item -Path $dir -Recurse -Force -ErrorAction SilentlyContinue }
    Write-Host '지웠습니다: Live HTML 추가 기능. PowerPoint를 다시 열면 적용됩니다.' -ForegroundColor Green
}
