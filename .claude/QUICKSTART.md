# Quick Start — Gearbox Analyst with MCP Server

## For anyone cloning this branch

### Step 1: One-time setup (5 minutes)

```bash
cd d:\MI\Onyx\POCs\gear_box_analyst_poc
py -m src build-baselines
```

This builds the knowledge store and sensor baselines (required once per environment).

### Step 2: Start the MCP server

**Windows (Batch):**
```bash
.\.claude\start-mcp.bat
```

**Windows (PowerShell):**
```powershell
.\.claude\start-mcp.ps1
```

**macOS/Linux:**
```bash
py -m mcp_server.gearbox_mcp
```

You'll see:
```
Loaded knowledge store
Loaded baselines
MCP server listening on stdio
```

**Keep this terminal open in the background.** This is your investigation engine.

### Step 3: Use Claude Code

Open Claude Code in the project root and ask questions naturally:

```
"investigate d7"
"compare d4 and d10"
"what's the gmf for the hss stage?"
```

Results come back **instantly** without subprocess overhead.

## What changed?

| Before | After |
|--------|-------|
| Bash subprocess calls | Direct MCP tool invocation |
| 2–5 second latency | <100ms latency |
| "Skill running..." message | Direct results |
| Python CLI bottleneck | In-process investigation |

## Files created for MCP setup

```
.claude/
├── mcp.json              ← MCP server configuration (Claude Code reads this)
├── start-mcp.bat         ← Windows startup script
├── start-mcp.ps1         ← PowerShell startup script
├── MCP_SETUP.md          ← Detailed MCP documentation
├── QUICKSTART.md         ← This file
└── settings.json         ← Updated to enable MCP servers
```

## Troubleshooting

**"MCP server not responding"**
→ Check that the startup terminal is still open and shows `MCP server listening`

**"Investigation failed"**
→ Check server terminal for errors; restart the server

**"Which terminal should run the MCP server?"**
→ A separate, persistent terminal (keep it open). Not the Claude Code terminal.

## Architecture

```
┌─────────────────┐
│   Claude Code   │
│   (main IDE)    │
└────────┬────────┘
         │
         │ MCP protocol
         │ (local IPC)
         ↓
┌──────────────────────────┐
│   MCP Server Process     │
│  (separate terminal)     │
│                          │
│  • investigate(D7)       │
│  • get_case(D4)          │
│  • compare(D4, D10)      │
│  • get_gmf(hss)          │
└──────────────────────────┘
```

Both talk to the same Python backend (case store, knowledge, etc.) with zero subprocess overhead.

## Next time you clone

1. `py -m src build-baselines` (once)
2. `.\.claude\start-mcp.bat` (each session)
3. Start Claude Code and ask questions

Done. No manual setup beyond that.
