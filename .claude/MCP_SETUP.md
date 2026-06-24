# MCP Server Setup

The Gearbox Analyst system uses an MCP (Model Context Protocol) server to provide direct access to investigations without subprocess overhead.

## Quick Start

### 1. One-time setup (first time only)

```bash
cd d:\MI\Onyx\POCs\gear_box_analyst_poc
py -m src build-baselines
```

### 2. Start the MCP server

In a **separate terminal** (keep it running in the background):

```bash
cd d:\MI\Onyx\POCs\gear_box_analyst_poc
py -m mcp_server.gearbox_mcp
```

Output should show:
```
Loaded knowledge store
Loaded baselines
MCP server running...
```

### 3. Use Claude Code as normal

Once the MCP server is running, all investigation requests go directly through the MCP server:

```
"compare d4 and d10"
```

Results come back instantly without intermediate "skill running" messages.

## How it works

**Before (subprocess):**
```
User request → Claude Code → Bash tool → Python CLI → Investigation → Result
                                         (subprocess call)
```

**After (MCP):**
```
User request → Claude Code → MCP tool (direct in-process) → Investigation → Result
```

## MCP Server Features

The MCP server exposes these tools:

- **investigate(recording_id)** — Run full investigation on D# or H# recording
- **get_case(recording_id)** — Load cached case from case_store
- **list_cases(filter)** — List all available cases (filtered by D/H prefix)
- **get_sensor_screening(recording_id)** — Get RMS and alarm status per sensor
- **get_bearing_frequencies(sensor_id, rpm)** — Query BPFO/BPFI/BSF/FTF
- **get_gmf(stage, rpm)** — Query gear mesh frequency
- **get_failure_mode(failure_mode_id)** — Get failure mode definition and mechanism

## Troubleshooting

**"MCP server not responding"**
- Ensure the server terminal is running (check for "MCP server running" message)
- Check that baselines were built: `py -m src build-baselines`
- Restart the server terminal

**"ModuleNotFoundError: mcp_server"**
- Make sure you're in the project root directory
- Run from: `d:\MI\Onyx\POCs\gear_box_analyst_poc`

**"Investigation failed"**
- Check server terminal for error messages
- Verify `data/Damaged/` and `data/Healthy/` directories exist with .mat files

## Auto-start (Optional)

To auto-start the MCP server when Claude Code opens:

1. Create a hook in `.claude/settings.json` (future enhancement)
2. Or use a terminal multiplexer (tmux, screen) to keep the server running

## Files

- `.claude/mcp.json` — MCP server configuration (Claude Code reads this)
- `mcp_server/gearbox_mcp.py` — MCP server implementation
- `.claude/settings.json` → `mcp_servers` section enables MCP integration

## Next Steps

- [ ] Start MCP server in a terminal
- [ ] Run `compare d4 d10` and verify instant results
- [ ] Check that intermediate "skill running" messages are gone
