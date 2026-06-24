# Start Gearbox Analyst MCP Server
# Run: .\start-mcp.ps1 (from .claude directory)

Write-Host "`n========================================`nGearbox Analyst MCP Server Startup`n========================================`n" -ForegroundColor Cyan

# Get the project root (parent of .claude)
$script_dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$project_root = Split-Path -Parent $script_dir

Set-Location $project_root
Write-Host "Working directory: $project_root`n" -ForegroundColor Gray

# Check if baselines exist
$baseline_dir = Join-Path $project_root "knowledge" "active"
$baselines_exist = Test-Path (Join-Path $baseline_dir "*.json") -PathType Leaf

if (-not $baselines_exist) {
    Write-Host "[!] Baselines not found. Building..." -ForegroundColor Yellow
    py -m src build-baselines

    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to build baselines`n" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "[OK] Baselines built`n" -ForegroundColor Green
}

Write-Host "[*] Starting MCP server..." -ForegroundColor Cyan
Write-Host "[*] Keep this terminal running in the background`n" -ForegroundColor Cyan

Write-Host "To test the server, run from Claude Code:" -ForegroundColor Gray
Write-Host '  "investigate d7"' -ForegroundColor Gray
Write-Host '  "compare d4 and d10"' -ForegroundColor Gray
Write-Host "`nTo stop the server, close this terminal.`n" -ForegroundColor Gray

py -m mcp_server.gearbox_mcp

if ($LASTEXITCODE -ne 0) {
    Write-Host "`n[ERROR] MCP server failed to start`n" -ForegroundColor Red
    Write-Host "Troubleshooting:" -ForegroundColor Yellow
    Write-Host "- Verify Python is installed: py --version" -ForegroundColor Gray
    Write-Host "- Check you're in the project directory" -ForegroundColor Gray
    Write-Host "- Review error messages above" -ForegroundColor Gray
    Write-Host "`n"
    Read-Host "Press Enter to exit"
    exit 1
}
