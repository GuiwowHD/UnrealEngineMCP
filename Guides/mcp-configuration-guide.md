# MCP Configuration Guide for AI Clients

This guide explains how to configure the Unreal MCP Server with various AI clients.

## Supported AI Clients

| Client | Status | Notes |
|--------|--------|-------|
| **TRAE IDE** | ✅ Supported | Native MCP support |
| **GitHub Copilot** | ✅ Supported | Via VS Code extension |
| **Claude Desktop** | ✅ Supported | Native MCP support |
| **Cursor** | ✅ Supported | Native MCP support |
| **Windsurf** | ✅ Supported | Native MCP support |

---

## TRAE IDE Configuration

TRAE IDE has native MCP support. Configure as follows:

### Step 1: Locate Configuration File

TRAE stores MCP configuration in:
- **Windows**: `%USERPROFILE%\.trae\mcp.json`
- **macOS**: `~/.trae/mcp.json`
- **Linux**: `~/.trae/mcp.json`

### Step 2: Add MCP Server

Edit the `mcp.json` file:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ],
            "description": "Unreal Engine MCP Server"
        }
    }
}
```

### Step 3: Restart TRAE

Restart TRAE IDE to load the MCP server.

### ChatGLM Optimization for TRAE

TRAE works best with ChatGLM models. The MCP server includes special optimizations:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ],
            "description": "Unreal Engine MCP Server - ChatGLM Optimized",
            "env": {
                "CHATGLM_OPTIMIZATION": "enabled"
            }
        }
    }
}
```

---

## GitHub Copilot Configuration

GitHub Copilot in VS Code can use MCP through extensions.

### Option A: Using Continue Extension

1. Install the [Continue extension](https://marketplace.visualstudio.com/items?itemName=Continue.continue) for VS Code
2. Open Continue settings (Cmd/Ctrl + Shift + P → "Continue: Open Settings")
3. Add MCP server configuration:

```json
{
    "models": [...],
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

### Option B: Using Copilot Chat with MCP

For GitHub Copilot Chat to work with MCP, you need:

1. VS Code with GitHub Copilot extension
2. A MCP bridge extension (like "MCP for Copilot")
3. Configure the bridge to point to the Unreal MCP server

Configuration in VS Code `settings.json`:

```json
{
    "github.copilot.chat.mcp.enabled": true,
    "mcp.servers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

---

## Claude Desktop Configuration

### Windows

Edit `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

### macOS

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "/path/to/unreal-engine-mcp/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

---

## Cursor Configuration

Edit `.cursor/mcp.json` in your project:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

---

## Windsurf Configuration

Edit `~/.config/windsurf/mcp.json`:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [
                "--directory",
                "C:/Users/15989/Desktop/unreal-engine-mcp-main/Python",
                "run",
                "unreal_mcp_server_advanced.py"
            ]
        }
    }
}
```

---

## UE 5.7 Configuration

For Unreal Engine 5.7, update the plugin path:

### Plugin Installation

Copy the plugin to your UE 5.7 installation:

```bash
# Windows
xcopy /E /I "C:\Users\15989\Desktop\unreal-engine-mcp-main\UnrealMCP" "C:\CreateDrem\UE_5.7\Engine\Plugins\UnrealMCP"

# Or for project-specific installation
xcopy /E /I "C:\Users\15989\Desktop\unreal-engine-mcp-main\UnrealMCP" "YourProject\Plugins\UnrealMCP"
```

### Enable Plugin

1. Open your project in UE 5.7
2. Go to Edit → Plugins
3. Search for "UnrealMCP"
4. Enable the plugin
5. Restart the editor

---

## Troubleshooting

### Common Issues

1. **"uv not found"**
   - Install uv: `pip install uv`
   - Or use full path: `"command": "C:/Users/YourName/.local/bin/uv"`

2. **"Connection refused"**
   - Ensure Unreal Engine is running
   - Check that the MCP plugin is enabled
   - Verify port 55557 is not blocked by firewall

3. **"Module not found"**
   - Run `uv sync` in the Python directory
   - Check Python version (3.12+ required)

4. **ChatGLM not responding properly**
   - Enable ChatGLM optimization in config
   - Use Chinese for better results with ChatGLM models

### Testing the Connection

Test MCP server connectivity:

```bash
cd Python
uv run unreal_mcp_server_advanced.py
```

You should see:
```
Starting Advanced MCP server with stdio transport
```

---

## Environment Variables

Optional environment variables for advanced configuration:

| Variable | Description | Default |
|----------|-------------|---------|
| `UNREAL_MCP_HOST` | Unreal Engine host | `127.0.0.1` |
| `UNREAL_MCP_PORT` | Unreal Engine port | `55557` |
| `CHATGLM_OPTIMIZATION` | Enable ChatGLM optimizations | `disabled` |
| `MCP_LOG_LEVEL` | Logging level | `INFO` |

Example with environment variables:

```json
{
    "mcpServers": {
        "unrealMCP": {
            "command": "uv",
            "args": [...],
            "env": {
                "UNREAL_MCP_PORT": "55557",
                "CHATGLM_OPTIMIZATION": "enabled",
                "MCP_LOG_LEVEL": "DEBUG"
            }
        }
    }
}
```
