## Update 02/14/2026

---

This repository contains the **MCP (Model Context Protocol) server** for Unreal Engine, a powerful tool for controlling Unreal through AI clients like Claude, Cursor, TRAE, GitHub Copilot, ChatGLM, and other MCP Hosts.

### 🆕 NEW: Extended AI Client Support

**Now supporting more AI clients with optimized integrations:**

| AI Client | Status | Optimization |
|-----------|--------|--------------|
| **TRAE IDE** | ✅ Full Support | Native MCP integration |
| **GitHub Copilot** | ✅ Full Support | VS Code extension bridge |
| **ChatGLM (智谱AI)** | ✅ Full Support | Specialized Chinese optimization |
| **Claude Desktop** | ✅ Full Support | Native MCP support |
| **Cursor** | ✅ Full Support | Native MCP support |
| **Windsurf** | ✅ Full Support | Native MCP support |

### 🆕 NEW: Extended Blueprint Node Types (100+ Nodes)

**Massively expanded node support for UE 5.7:**

| Category | Nodes | Examples |
|----------|-------|----------|
| **Math** | 17+ | Add, Subtract, Multiply, Divide, Clamp, Lerp, Random, Sin, Cos, Tan |
| **String** | 11+ | Concat, Length, Contains, Replace, Split, ToUpper, ToLower, Format |
| **Array** | 12+ | Add, Remove, Get, Length, Clear, Contains, Find, Insert, Resize |
| **Map** | 8+ | Add, Remove, Find, Contains, Keys, Values, Length, Clear |
| **Set** | 6+ | Add, Remove, Contains, Length, Clear, ToArray |
| **Flow Control** | 9+ | ForEachLoop, ForLoop, WhileLoop, DoOnce, DoN, FlipFlop, Gate |
| **Delay/Timing** | 7+ | Delay, RetriggerableDelay, SetTimer, ClearTimer, GetGameTime |
| **Actor/Component** | 10+ | GetOwner, GetComponentByClass, GetActorLocation, LineTrace |
| **Physics** | 7+ | AddImpulse, AddForce, SetSimulatePhysics, SetVelocity |
| **UI/UMG** | 7+ | CreateWidget, AddToViewport, SetVisibility, SetText |
| **Audio** | 4+ | PlaySoundAtLocation, PlaySoundAttached, StopSound |
| **Animation** | 4+ | PlayMontage, StopMontage, GetAnimInstance |
| **AI/BehaviorTree** | 5+ | RunBehaviorTree, GetBlackboard, SetBlackboardValue |
| **GameplayTags** | 4+ | HasTag, AddTag, RemoveTag, GetAllTags |
| **Utility** | 15+ | BreakVector, MakeVector, BreakRotator, IsValid, MakeColor |

We've also built **The Flop Agent**, a fully autonomous AI agent that runs inside Unreal and goes far beyond the MCP server with full Blueprint editing, world building, and chat directly in the editor.


### FULL BLUEPRINT CREATION AND EDITING
Full Blueprint creation and modification is now available inside the Unreal Editor. The agent goes beyond analysis and directly builds and edits Blueprint logic from natural language. You describe what you want. The agent handles structure, nodes, connections, and verification.

**You can:**
- Create new Blueprints from scratch
- Add or modify variables, components, events, and functions
- Update graph logic and node connections
- Expand existing systems without manually wiring everything
- Automatically compile and validate changes after edits

The agent analyzes the Blueprint, plans the edits, executes them in the editor, then compiles to confirm everything works. Blueprint iteration speed increases dramatically when you remove manual node wiring from the loop. This is the first iteration of our Blueprint modification, more improvements are in progress.

<img width="800" alt="Flop AI creating a health system in BP_MyPlayer2 from a natural language prompt" src="blueprint_modification2.png" />

<img width="800" alt="Flop AI building a full combat system in BP_Combat99 with health, armor, stamina, combo, and more" src="blueprint_modification.png" />

### CHAT RIGHT INSIDE UNREAL
The agent runs in an embedded browser directly in the Unreal Editor. Open the FlopAI panel and chat while you work on your scene—no switching windows.

### UNREAL VERSION SUPPORT
v0.7 supports Unreal Engine 5.5, 5.6, and 5.7.

### BUILDING AND WORLD CREATION
The agent executes complex multi-step builds: creating materials, placing actors, building structures, and verifying as it goes. With premium reasoning models (e.g. Claude Opus 4.5), you can drive full environments from a single prompt.

### 3D GENERATION QUALITY TIERS
Text and image to 3D has three quality levels: **Good** (fast iteration), **High Quality** (balanced), and **Very High Quality** (maximum detail, longer generation).


---

# The Most Advanced MCP Server for Unreal Engine

**Control Unreal Engine 5.5+ through AI with natural language** — This MCP server enables AI clients to build incredible 3D worlds and architectural masterpieces. Create entire towns, medieval castles, modern mansions, challenging mazes, and complex structures with AI-powered commands.


## Featured Capabilities

### Complete Blueprint Visual Scripting

**Program Blueprints entirely through AI** with comprehensive node creation, graph management, and variable systems.

```bash
# Create complex Blueprint logic with control flow, variables, and functions
> "Create a Blueprint with a health system that tracks damage and triggers a death event"
→ create_blueprint() + create_variable() + add_node() + connect_nodes()

# Support for 23+ node types across 6 categories:
# Control Flow: Branch, Comparison, Switch (Byte/Enum/Integer), ExecutionSequence
# Data: VariableGet, VariableSet, MakeArray
# Casting: DynamicCast, ClassDynamicCast, CastByteToEnum
# Utility: Print, CallFunction, Select, SpawnActor
# Specialized: Timeline, GetDataTableRow, AddComponentByClass, Self, Knot
# Animation: PlayAnimation, StopAnimation, Timeline nodes
```

**Advanced Blueprint Features:**
- **Function Management**: Create custom functions with inputs/outputs, rename, and delete
- **Variable System**: Full property control (public/private, replication, tooltips, ranges, units)
- **Node Properties**: Dynamic pin management, type modification, semantic editing
- **Graph Analysis**: Read complete Blueprint content, analyze execution flow, inspect variables
- **Connection System**: Wire nodes together with automatic type validation

### World Building & Architecture  
```bash
# Create massive futuristic cities with skyscrapers, flying cars, and advanced infrastructure
> "Build a massive futuristic city with towering skyscrapers"
→ create_town(town_size="massive", architectural_style="futuristic", building_density=0.95)

# Build complex multi-room houses with windows, doors, and roofs
> "Create a Victorian mansion complex with east and west wing houses."
→ construct_house(house_style="mansion", width=1500, height=900)
```

### Intelligent Mazes
```bash
# Generate solvable mazes with guaranteed paths using recursive backtracking
> "Make a 15x15 maze with high walls"
→ create_maze(rows=15, cols=15, wall_height=4, cell_size=250)
```

---

## Complete Tool Arsenal

| **Category** | **Tools** | **Description** |
|--------------|-----------|-----------------|
| **Blueprint Visual Scripting** | `add_node`, `connect_nodes`, `delete_node`, `set_node_property`, `create_variable`, `set_blueprint_variable_properties`, `create_function`, `add_function_input`, `add_function_output`, `delete_function`, `rename_function` | Complete Blueprint programming with 100+ node types, variables with full property control, custom functions, and dynamic graph management |
| **Extended Nodes** | `MathAdd`, `MathSubtract`, `MathClamp`, `MathLerp`, `StringConcat`, `ForEachLoop`, `Delay`, `BreakVector`, `MakeVector`, `IsValid`, etc. | Extended node types for Math, String, Array, Map, Set, Flow Control, Physics, UI, Audio, Animation, AI |
| **Blueprint Analysis** | `read_blueprint_content`, `analyze_blueprint_graph`, `get_blueprint_variable_details`, `get_blueprint_function_details` | Deep inspection of Blueprint structure, event graphs, execution flow, variables, and functions |
| **World Building** | `create_town`, `construct_house`, `construct_mansion`, `create_tower`, `create_arch`, `create_staircase` | Build complex architectural structures and entire settlements |
| **Epic Structures** | `create_castle_fortress`, `create_suspension_bridge`, `create_aqueduct` | Massive engineering marvels and medieval fortresses |
| **Level Design** | `create_maze`, `create_pyramid`, `create_wall` | Design challenging game levels and puzzles |
| **Physics & Materials** | `spawn_physics_blueprint_actor`, `set_physics_properties`, `get_available_materials`, `apply_material_to_actor`, `apply_material_to_blueprint`, `set_mesh_material_color` | Create realistic physics simulations and material systems |
| **Blueprint System** | `create_blueprint`, `compile_blueprint`, `add_component_to_blueprint`, `set_static_mesh_properties` | Visual scripting and custom actor creation |
| **Actor Management** | `get_actors_in_level`, `find_actors_by_name`, `delete_actor`, `set_actor_transform`, `get_actor_material_info` | Precise control over scene objects and inspection |

---

## Lightning-Fast Setup

### Prerequisites
- **Unreal Engine 5.5+** (5.5, 5.6, 5.7 supported)
- **Python 3.12+**
- **MCP Client** (TRAE, GitHub Copilot, Claude Desktop, Cursor, Windsurf, or ChatGLM)

### 1. Setup Options

**Option A: Use the Pre-Built Project (Recommended for Quick Start)**
```bash
# Clone the repository
git clone https://github.com/GuiwowHD/UnrealEngineMCP.git
cd UnrealEngineMCP


```

**Option B: Add Plugin to Your Existing Project**
```bash
# Copy the plugin to your project
cp -r UnrealMCP/ YourProject/Plugins/

# Enable in Unreal Editor
Edit → Plugins → Search "UnrealMCP" → Enable → Restart Editor
```

**Option C: Install for All Projects**
```bash
# Copy to Engine plugins folder (available to all projects)
cp -r UnrealMCP/ "C:/Program Files/Epic Games/UE_5.5/Engine/Plugins/"

# Enable in any project through the Plugin Browser
Edit → Plugins → Search "UnrealMCP" → Enable
```

#### Extra steps for Mac
If you're on macOS and Unreal Engine fails to open the project due to compilation errors, you'll need to manually compile the C++ plugin first. To do so, follow these steps:

##### Step 1: Check Your Xcode Version

```bash
xcodebuild -version
xcrun --show-sdk-version
```

Note your Xcode version number (e.g., `26.0.1`, `16.0`, `15.2`, etc.). If your version is newer than 16.0, you'll need to patch the Unreal Engine SDK configuration.

##### Step 2: Patch Unreal Engine SDK Configuration

Edit the file at your Unreal Engine installation (replace `UE_5.X` with your version):

```bash
# Path to edit:
/Users/Shared/Epic Games/UE_5.X/Engine/Config/Apple/Apple_SDK.json
```

Update the following values:

**Change 1:** Update `MaxVersion` to support your Xcode version
```json
{
  "MaxVersion": "YOUR_XCODE_VERSION.9.0",  // e.g., "26.9.0" if you have Xcode 26.x
}
```
Replace `YOUR_XCODE_VERSION` with your major Xcode version from Step 1.

**Change 2:** Add LLVM version mapping for your Xcode version (add to the `AppleVersionToLLVMVersions` array)
```json
{
  "AppleVersionToLLVMVersions": [
    "14.0.0-14.0.0",
    "14.0.3-15.0.0",
    "15.0.0-16.0.0",
    "16.0.0-17.0.6",
    "16.3.0-19.1.4",
    "YOUR_XCODE_VERSION.0.0-19.1.4"  // e.g., "26.0.0-19.1.4" for Xcode 26.x
  ]
}
```
Replace `YOUR_XCODE_VERSION` with your major Xcode version from Step 1.

##### Step 3: Compile the Plugin

Run the Unreal Build Tool to compile the project:

```bash
"/Users/Shared/Epic Games/UE_5.X/Engine/Build/BatchFiles/Mac/Build.sh" \
  UnrealEditor Mac Development \
  -Project="/path/to/unreal-engine-mcp/FlopperamUnrealMCP/FlopperamUnrealMCP.uproject" \
  -WaitMutex
```

Replace:
- `UE_5.X` with your Unreal Engine version (e.g., `UE_5.5`)
- `/path/to/unreal-engine-mcp/` with the actual path to your cloned repository

##### Step 4: Open the Project

Once compilation succeeds, you can open `FlopperamUnrealMCP.uproject` in Unreal Engine.

### 2. Launch the MCP Server

```bash
cd Python
uv run unreal_mcp_server_advanced.py
```

### 3. Configure Your AI Client

Add this to your MCP configuration:

**Cursor**: `.cursor/mcp.json`
**Claude Desktop**: `~/.config/claude-desktop/mcp.json`
**Windsurf**: `~/.config/windsurf/mcp.json`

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

Note that on Mac, and sometimes on Windows, you may have to replace the "uv" string passed as the value to "command" in the above `mcp.json` file with the exact absolute path to the uv executable. To get that path, run one of these commands:
- Mac: `which uv`
- Windows: `where uv`

> **Having issues with setup?** Check our [Debugging & Troubleshooting Guide](DEBUGGING.md) for solutions to common problems like MCP installation errors and configuration issues.
>
> **Want to program Blueprints with AI?** Check our [Blueprint Graph Programming Guide](Guides/blueprint-graph-guide.md) to learn how to create nodes, connections, and variables programmatically.

### 4. Start Building!

```bash
> "Create a medieval castle with towers and walls"
> "Generate a town square with fountain and buildings"
> "Make a challenging maze for players to solve"
```

---

## Architecture

```mermaid
graph TB
    A[AI Client<br/>Cursor/Claude/Windsurf] -->|MCP Protocol| B[Python Server<br/>unreal_mcp_server_advanced.py]
    B -->|TCP Socket| C[C++ Plugin<br/>UnrealMCP]
    C -->|Native API| D[Unreal Engine 5.5+<br/>Editor & Runtime]
    
    B --> E[Advanced Tools]
    E --> F[World Building]
    E --> G[Physics Simulation]  
    E --> H[Blueprint System]
    
    C --> I[Actor Management]
    C --> J[Component System]
    C --> K[Material System]
```

**Performance**: Native C++ plugin ensures minimal latency for real-time control
**Reliability**: Robust TCP communication with automatic reconnection
**Flexibility**: Full access to Unreal's actor, component, and Blueprint systems

---

## Community & Support

**Join our community and get help building amazing worlds!**

### Connect With Us
- **YouTube**: [youtube.com/@flopperam](https://youtube.com/@flopperam) - Tutorials, showcases, and development updates
- **Discord**: [discord.gg/8yr1RBv](https://discord.gg/3KNkke3rnH) - Get help, share creations, and discuss the plugin
- **Twitter/X**: [twitter.com/Flopperam](https://twitter.com/Flopperam) - Latest news and quick updates  
- **TikTok**: [tiktok.com/@flopperam](https://tiktok.com/@flopperam) - Quick tips and amazing builds

### Get Help & Share
- **Setup Issues?** Check our [Debugging & Troubleshooting Guide](DEBUGGING.md) first
- **Questions?** Ask in our Discord server for real-time support
- **Bug reports?** Open an issue on GitHub with reproduction steps
- **Feature ideas?** Join the discussion in our community channels

---

## License
MIT License - Build amazing things freely.
