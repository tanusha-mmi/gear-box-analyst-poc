@echo off
REM Start Gearbox Analyst MCP Server
REM This script runs the MCP server in the background

setlocal enabledelayedexpansion

echo.
echo ========================================
echo Gearbox Analyst MCP Server Startup
echo ========================================
echo.

REM Get the directory this script is in
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%.."

echo Working directory: %CD%
echo.

REM Check if baselines exist
if not exist "knowledge\active\*.json" (
    echo [!] Baselines not found. Building...
    py -m src build-baselines
    if errorlevel 1 (
        echo [ERROR] Failed to build baselines
        pause
        exit /b 1
    )
    echo [OK] Baselines built
    echo.
)

echo [*] Starting MCP server...
echo [*] Keep this terminal running in the background
echo.
echo To test the server, run from Claude Code:
echo   "investigate d7"
echo   "compare d4 and d10"
echo.
echo To stop the server, close this terminal.
echo.

py -m mcp_server.gearbox_mcp

if errorlevel 1 (
    echo.
    echo [ERROR] MCP server failed to start
    echo.
    echo Troubleshooting:
    echo - Verify Python is installed: py --version
    echo - Check you're in the project directory
    echo - Review error messages above
    echo.
    pause
    exit /b 1
)
