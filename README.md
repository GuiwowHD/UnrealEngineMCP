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


### Get Help & Share
- **Setup Issues?** Check our [Debugging & Troubleshooting Guide](DEBUGGING.md) first
---

#中文版


# Unreal Engine 模型上下文协议 (MCP) 服务器

## 更新于 2026年2月14日

---

本仓库包含用于 **Unreal Engine 的 MCP (模型上下文协议) 服务器**，这是一个功能强大的工具，可以通过像 Claude、Cursor、TRAE、GitHub Copilot、ChatGLM 以及其他 MCP 宿主等 AI 客户端来控制 Unreal。

### 🆕 新增：扩展 AI 客户端支持

**现已支持更多 AI 客户端，并提供了优化的集成方案：**

| AI 客户端 | 状态 | 优化说明 |
|-----------|--------|--------------|
| **TRAE IDE** | ✅ 完全支持 | 原生 MCP 集成 |
| **GitHub Copilot** | ✅ 完全支持 | VS Code 扩展桥接 |
| **ChatGLM (智谱AI)** | ✅ 完全支持 | 专门的中文优化 |
| **Claude Desktop** | ✅ 完全支持 | 原生 MCP 支持 |
| **Cursor** | ✅ 完全支持 | 原生 MCP 支持 |
| **Windsurf** | ✅ 完全支持 | 原生 MCP 支持 |

### 🆕 新增：扩展蓝图节点类型 (100+ 节点)

**为 UE 5.7 大规模扩展了节点支持：**

| 类别 | 节点数 | 示例 |
|----------|-------|----------|
| **数学** | 17+ | Add, Subtract, Multiply, Divide, Clamp, Lerp, Random, Sin, Cos, Tan |
| **字符串** | 11+ | Concat, Length, Contains, Replace, Split, ToUpper, ToLower, Format |
| **数组** | 12+ | Add, Remove, Get, Length, Clear, Contains, Find, Insert, Resize |
| **映射表** | 8+ | Add, Remove, Find, Contains, Keys, Values, Length, Clear |
| **集合** | 6+ | Add, Remove, Contains, Length, Clear, ToArray |
| **流程控制** | 9+ | ForEachLoop, ForLoop, WhileLoop, DoOnce, DoN, FlipFlop, Gate |
| **延迟/定时** | 7+ | Delay, RetriggerableDelay, SetTimer, ClearTimer, GetGameTime |
| **Actor/组件** | 10+ | GetOwner, GetComponentByClass, GetActorLocation, LineTrace |
| **物理** | 7+ | AddImpulse, AddForce, SetSimulatePhysics, SetVelocity |
| **UI/UMG** | 7+ | CreateWidget, AddToViewport, SetVisibility, SetText |
| **音频** | 4+ | PlaySoundAtLocation, PlaySoundAttached, StopSound |
| **动画** | 4+ | PlayMontage, StopMontage, GetAnimInstance |
| **AI/行为树** | 5+ | RunBehaviorTree, GetBlackboard, SetBlackboardValue |
| **GameplayTags** | 4+ | HasTag, AddTag, RemoveTag, GetAllTags |
| **工具类** | 15+ | BreakVector, MakeVector, BreakRotator, IsValid, MakeColor |

我们还构建了 **The Flop Agent**，这是一个完全自主的 AI 智能体，运行在 Unreal 内部，其功能远超 MCP 服务器，能够在编辑器内直接进行完整的蓝图编辑、世界构建和聊天。

### 完整的蓝图创建与编辑
现在 Unreal Editor 内部已支持完整的蓝图创建和修改。此智能体超越了分析功能，可直接根据自然语言描述构建和编辑蓝图逻辑。你描述想要什么，智能体负责处理结构、节点、连接和验证。

**你可以：**
- 从零开始创建新的蓝图
- 添加或修改变量、组件、事件和函数
- 更新图表逻辑和节点连接
- 扩展现有系统，无需手动连接所有线路
- 编辑后自动编译并验证更改

智能体会分析蓝图，规划编辑内容，在编辑器中执行，然后编译以确认一切工作正常。当你从循环中移除手动连接节点的工作后，蓝图迭代速度将显著提高。这是我们蓝图修改功能的第一版迭代，更多改进正在进行中。

<img width="800" alt="Flop AI 根据自然语言提示在 BP_MyPlayer2 中创建健康系统" src="blueprint_modification2.png" />

<img width="800" alt="Flop AI 在 BP_Combat99 中构建包含健康、护甲、耐力、连击等内容的完整战斗系统" src="blueprint_modification.png" />

### 直接在 UNREAL 内部聊天
智能体直接在 Unreal Editor 内嵌的浏览器中运行。打开 FlopAI 面板，在编辑场景时即可聊天——无需切换窗口。

### 支持的 UNREAL 引擎版本
v0.7 支持 Unreal Engine 5.5、5.6 和 5.7。

### 构建与世界创建
智能体能执行复杂的多步骤构建：创建材质、放置 Actor、构建结构体并在此过程中进行验证。使用高级推理模型（例如 Claude Opus 4.5），你可以通过单个提示驱动完整的环境创建。

### 3D 生成质量等级
文本和图像转 3D 有三个质量等级：**良好**（快速迭代）、**高质量**（平衡）和**极高品质**（最大细节，生成时间更长）。

---

# 最先进的 Unreal Engine MCP 服务器

**通过 AI 使用自然语言控制 Unreal Engine 5.5+** —— 这款 MCP 服务器使 AI 客户端能够构建令人惊叹的 3D 世界和建筑杰作。通过 AI 驱动的命令，创建整个城镇、中世纪城堡、现代豪宅、具有挑战性的迷宫和复杂的结构。

## 特色功能

### 完整的蓝图视觉脚本

**完全通过 AI 编写蓝图**，支持全面的节点创建、图表管理和变量系统。

bash
创建包含控制流、变量和函数的复杂蓝图逻辑

"创建一个具有健康系统的蓝图，用于追踪伤害并触发死亡事件"

→ create_blueprint() + create_variable() + add_node() + connect_nodes()

支持 6 个类别、23+ 种节点类型：

控制流: Branch, Comparison, Switch (Byte/Enum/Integer), ExecutionSequence

数据: VariableGet, VariableSet, MakeArray

类型转换: DynamicCast, ClassDynamicCast, CastByteToEnum

工具类: Print, CallFunction, Select, SpawnActor

专用节点: Timeline, GetDataTableRow, AddComponentByClass, Self, Knot

动画: PlayAnimation, StopAnimation, Timeline nodes



**高级蓝图功能：**
- **函数管理**：创建具有输入/输出的自定义函数，并可重命名和删除
- **变量系统**：完整的属性控制（公开/私有、复制、工具提示、范围、单位）
- **节点属性**：动态引脚管理、类型修改、语义编辑
- **图表分析**：读取完整的蓝图内容，分析执行流程，检查变量
- **连接系统**：使用自动类型验证将节点连接在一起

### 世界构建与建筑
bash
创建拥有摩天大楼、飞行汽车和先进基础设施的巨大未来城市

"建造一个拥有高耸摩天大楼的巨大未来城市"

→ create_town(town_size="massive", architectural_style="futuristic", building_density=0.95)

建造带有窗户、门和屋顶的复杂多房间房屋

"创建一个带有东、西翼楼的维多利亚式豪宅建筑群。"

→ construct_house(house_style="mansion", width=1500, height=900)


### 智能迷宫
bash
使用递归回溯算法生成带有保证路径的可解迷宫

"制作一个 15x15 的迷宫，墙要高"

→ create_maze(rows=15, cols=15, wall_height=4, cell_size=250)


---

## 完整的工具库

| **类别** | **工具** | **描述** |
|--------------|-----------|-----------------|
| **蓝图视觉脚本** | `add_node`, `connect_nodes`, `delete_node`, `set_node_property`, `create_variable`, `set_blueprint_variable_properties`, `create_function`, `add_function_input`, `add_function_output`, `delete_function`, `rename_function` | 完整的蓝图编程，支持 100+ 节点类型，具有完全属性控制的变量，自定义函数和动态图表管理 |
| **扩展节点** | `MathAdd`, `MathSubtract`, `MathClamp`, `MathLerp`, `StringConcat`, `ForEachLoop`, `Delay`, `BreakVector`, `MakeVector`, `IsValid`, 等 | 用于数学、字符串、数组、映射表、集合、流程控制、物理、UI、音频、动画、AI 的扩展节点类型 |
| **蓝图分析** | `read_blueprint_content`, `analyze_blueprint_graph`, `get_blueprint_variable_details`, `get_blueprint_function_details` | 深度检查蓝图结构、事件图表、执行流程、变量和函数 |
| **世界构建** | `create_town`, `construct_house`, `construct_mansion`, `create_tower`, `create_arch`, `create_staircase` | 构建复杂的建筑结构和整个聚居地 |
| **史诗结构** | `create_castle_fortress`, `create_suspension_bridge`, `create_aqueduct` | 大型工程奇迹和中世纪堡垒 |
| **关卡设计** | `create_maze`, `create_pyramid`, `create_wall` | 设计具有挑战性的游戏关卡和谜题 |
| **物理与材质** | `spawn_physics_blueprint_actor`, `set_physics_properties`, `get_available_materials`, `apply_material_to_actor`, `apply_material_to_blueprint`, `set_mesh_material_color` | 创建逼真的物理模拟和材质系统 |
| **蓝图系统** | `create_blueprint`, `compile_blueprint`, `add_component_to_blueprint`, `set_static_mesh_properties` | 视觉脚本和自定义 Actor 创建 |
| **Actor 管理** | `get_actors_in_level`, `find_actors_by_name`, `delete_actor`, `set_actor_transform`, `get_actor_material_info` | 对场景对象的精确控制和检查 |

---

## 极速安装

### 前提条件
- **Unreal Engine 5.5+** (支持 5.5, 5.6, 5.7)
- **Python 3.12+**
- **MCP 客户端** (TRAE, GitHub Copilot, Claude Desktop, Cursor, Windsurf, 或 ChatGLM)

### 1. 安装选项

**选项 A: 使用预构建项目 (快速启动推荐)**
bash
克隆仓库

git clone https://github.com/GuiwowHD/UnrealEngineMCP.git
cd UnrealEngineMCP


**选项 B: 将插件添加到您现有的项目**
bash
复制插件到您的项目

cp -r UnrealMCP/ 您的项目/Plugins/

在 Unreal Editor 中启用

编辑 → 插件 → 搜索 "UnrealMCP" → 启用 → 重启编辑器


**选项 C: 为所有项目安装**
bash
复制到引擎插件文件夹 (对所有项目可用)

cp -r UnrealMCP/ "C:/Program Files/Epic Games/UE_5.5/Engine/Plugins/"

通过插件浏览器在任何项目中启用

编辑 → 插件 → 搜索 "UnrealMCP" → 启用


#### Mac 系统的额外步骤
如果你在 macOS 上，并且 Unreal Engine 因编译错误而无法打开项目，你需要先手动编译 C++ 插件。请按照以下步骤操作：

##### 步骤 1: 检查你的 Xcode 版本

bash
xcodebuild -version
xcrun --show-sdk-version


记下你的 Xcode 版本号（例如 `26.0.1`、`16.0`、`15.2` 等）。如果你的版本比 16.0 新，则需要修补 Unreal Engine 的 SDK 配置。

##### 步骤 2: 修补 Unreal Engine SDK 配置

编辑你的 Unreal Engine 安装目录下的文件（将 `UE_5.X` 替换为你的版本）：

bash
需要编辑的路径：

/Users/Shared/Epic Games/UE_5.X/Engine/Config/Apple/Apple_SDK.json


更新以下值：

**修改 1:** 更新 `MaxVersion` 以支持你的 Xcode 版本
json
{
  "MaxVersion": "你的_Xcode_版本.9.0",  // 例如，如果你有 Xcode 26.x，则为 "26.9.0"
}

将 `你的_Xcode_版本` 替换为你在步骤 1 中查到的 Xcode 主版本号。

**修改 2:** 为你的 Xcode 版本添加 LLVM 版本映射（添加到 `AppleVersionToLLVMVersions` 数组）
json
{
  "AppleVersionToLLVMVersions": [
    "14.0.0-14.0.0",
    "14.0.3-15.0.0",
    "15.0.0-16.0.0",
    "16.0.0-17.0.6",
    "16.3.0-19.1.4",
    "你的_Xcode_版本.0.0-19.1.4"  // 例如，对于 Xcode 26.x，使用 "26.0.0-19.1.4"
  ]
}

将 `你的_Xcode_版本` 替换为你在步骤 1 中查到的 Xcode 主版本号。

##### 步骤 3: 编译插件

运行 Unreal Build Tool 来编译项目：

bash
"/Users/Shared/Epic Games/UE_5.X/Engine/Build/BatchFiles/Mac/Build.sh" \
  UnrealEditor Mac Development \
  -Project="/path/to/unreal-engine-mcp/FlopperamUnrealMCP/FlopperamUnrealMCP.uproject" \
  -WaitMutex


替换：
- `UE_5.X` 为你的 Unreal Engine 版本（例如 `UE_5.5`）
- `/path/to/unreal-engine-mcp/` 为你克隆仓库的实际路径

##### 步骤 4: 打开项目

一旦编译成功，你就可以在 Unreal Engine 中打开 `FlopperamUnrealMCP.uproject`。

### 2. 启动 MCP 服务器

bash
cd Python
uv run unreal_mcp_server_advanced.py


### 3. 配置你的 AI 客户端

将此添加到你的 MCP 配置中：

**Cursor**: `.cursor/mcp.json`
**Claude Desktop**: `~/.config/claude-desktop/mcp.json`
**Windsurf**: `~/.config/windsurf/mcp.json`

json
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


### 4. 开始构建！

bash
"创建一个带有塔楼和城墙的中世纪城堡"

"生成一个带有喷泉和建筑的城镇广场"

"制作一个供玩家解谜的、具有挑战性的迷宫"



---

## 架构

mermaid
graph TB
    A[AI 客户端<br/>Cursor/Claude/Windsurf] -->MCP 协议
 B[Python 服务器<br/>unreal_mcp_server_advanced.py]
    B -->TCP 套接字
 C[C++ 插件<br/>UnrealMCP]
    C -->原生 API
 D[Unreal Engine 5.5+<br/>编辑器 & 运行时]
    
    B --> E[高级工具]
    E --> F[世界构建]
    E --> G[物理模拟]  
    E --> H[蓝图系统]
    
    C --> I[Actor 管理]
    C --> J[组件系统]
    C --> K[材质系统]


**性能**：原生 C++ 插件确保实时控制的最小延迟
**可靠性**：具有自动重连功能的稳健 TCP 通信
**灵活性**：完全访问 Unreal 的 Actor、组件和蓝图系统

---

## 社区与支持

### 获取帮助与分享
- **安装问题？** 先查看我们的 [调试与故障排除指南](DEBUGGING.md)

---

## 许可证
MIT 许可证 - 自由构建奇妙的作品。
