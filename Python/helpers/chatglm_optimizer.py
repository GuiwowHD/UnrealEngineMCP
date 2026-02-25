"""
ChatGLM Model Optimization Module for Unreal MCP Server

This module provides specialized optimizations for ChatGLM models (GLM-4, GLM-5, etc.)
to improve response quality and tool calling accuracy when using the MCP server.

Features:
- Optimized prompt templates for Blueprint operations
- Structured output formatting for better tool calling
- Context-aware response generation
- Chinese language optimization
"""

import logging
import re
from typing import Dict, Any, Optional, List

logger = logging.getLogger("ChatGLMOptimizer")

CHATGLM_SYSTEM_PROMPT = """你是Unreal Engine 5的专业助手，通过MCP协议控制UE5编辑器。

## 核心能力
- Blueprint可视化编程：创建节点、连接、变量、函数
- 世界构建：城镇、城堡、迷宫、建筑
- Actor管理：生成、删除、变换场景对象
- 物理与材质：物理模拟、材质应用

## 工具调用规范
1. 每次只调用一个工具，等待结果后再继续
2. 使用准确的参数名称和类型
3. Blueprint操作需要先创建Blueprint再添加节点

## 常用工作流程
### 创建Blueprint逻辑:
1. create_blueprint(name, parent_class)
2. create_variable(blueprint_name, variable_name, variable_type)
3. add_node(blueprint_name, node_type, ...)
4. connect_nodes(blueprint_name, source_node_id, source_pin, target_node_id, target_pin)
5. compile_blueprint(blueprint_name)

### 生成Actor:
1. spawn_physics_blueprint_actor(name, mesh_path, location, mass, ...)

### 世界构建:
1. create_town(town_size, architectural_style, building_density, location)
2. create_castle_fortress(castle_size, architectural_style, location)
3. create_maze(rows, cols, cell_size, wall_height, location)
"""

CHATGLM_NODE_TYPE_GUIDE = """
## Blueprint节点类型参考

### 控制流节点 (Control Flow)
- Branch: 条件分支 (if/then/else)
- Comparison: 比较运算 (==, !=, <, >, AND, OR)
- Switch: Switch on Byte/Enum
- SwitchEnum: Switch on Enum Type
- SwitchInteger: Switch on Integer
- ExecutionSequence: 顺序执行多个输出

### 数据节点 (Data)
- VariableGet: 读取变量值
- VariableSet: 设置变量值
- MakeArray: 创建数组

### 类型转换节点 (Casting)
- DynamicCast: 动态类型转换
- ClassDynamicCast: 类引用转换
- CastByteToEnum: Byte转Enum

### 工具节点 (Utility)
- Print: 调试输出
- CallFunction: 调用函数
- Select: 条件选择
- SpawnActor: 生成Actor

### 专用节点 (Specialized)
- Timeline: 时间轴动画
- GetDataTableRow: 数据表查询
- AddComponentByClass: 动态添加组件
- Self: 自引用
- Knot: 连线整理节点

### 事件节点 (Event)
- Event (event_type="BeginPlay"): 开始事件
- Event (event_type="Tick"): 每帧事件
- Event (event_type="Destroyed"): 销毁事件
"""

CHATGLM_VARIABLE_TYPES = """
## 变量类型参考
- bool: 布尔值 (True/False)
- int: 整数
- float: 浮点数
- string: 字符串
- vector: 3D向量 (X, Y, Z)
- rotator: 旋转 (Pitch, Yaw, Roll)
- name: 名称类型
- text: 文本类型
- color: 颜色 (R, G, B, A)
- transform: 变换 (Location, Rotation, Scale)
"""


class ChatGLMOptimizer:
    """
    ChatGLM模型优化器
    
    提供针对ChatGLM系列模型的专门优化，包括：
    - 提示词优化
    - 工具调用格式化
    - 响应解析
    - 错误恢复
    """
    
    def __init__(self):
        self.system_prompt = CHATGLM_SYSTEM_PROMPT
        self.node_guide = CHATGLM_NODE_TYPE_GUIDE
        self.variable_types = CHATGLM_VARIABLE_TYPES
        self._context_cache = {}
    
    def get_optimized_system_prompt(self, task_type: str = "general") -> str:
        """
        获取针对特定任务类型优化的系统提示词
        
        Args:
            task_type: 任务类型
                - "general": 通用任务
                - "blueprint": Blueprint编程
                - "world_building": 世界构建
                - "actor_management": Actor管理
        
        Returns:
            优化后的系统提示词
        """
        base_prompt = self.system_prompt
        
        if task_type == "blueprint":
            return base_prompt + self.node_guide + self.variable_types
        elif task_type == "world_building":
            return base_prompt + self._get_world_building_guide()
        elif task_type == "actor_management":
            return base_prompt + self._get_actor_management_guide()
        
        return base_prompt
    
    def _get_world_building_guide(self) -> str:
        """获取世界构建指南"""
        return """
## 世界构建工具参考

### 城镇生成
create_town(
    town_size="medium",  # small/medium/large/metropolis
    architectural_style="modern",  # modern/medieval/suburban/downtown/futuristic/mixed
    building_density=0.7,  # 0.0-1.0
    location=[0, 0, 0]
)

### 城堡生成
create_castle_fortress(
    castle_size="large",  # small/medium/large/epic
    architectural_style="medieval",  # medieval/fantasy/gothic
    location=[0, 0, 0],
    include_siege_weapons=True,
    include_village=True
)

### 迷宫生成
create_maze(
    rows=8,
    cols=8,
    cell_size=300.0,
    wall_height=3,
    location=[0, 0, 0]
)

### 建筑生成
construct_house(width=1200, depth=1000, height=600, location=[0,0,0], house_style="modern")
construct_mansion(mansion_scale="large", location=[0, 0, 0])
create_tower(height=10, base_size=4, tower_style="cylindrical", location=[0, 0, 0])
"""
    
    def _get_actor_management_guide(self) -> str:
        """获取Actor管理指南"""
        return """
## Actor管理工具参考

### 获取场景中的Actor
get_actors_in_level()  # 获取所有Actor
find_actors_by_name(pattern="Cube*")  # 按名称搜索

### 变换Actor
set_actor_transform(
    name="ActorName",
    location=[100, 200, 300],  # 可选
    rotation=[0, 90, 0],  # 可选，角度
    scale=[1, 1, 1]  # 可选
)

### 删除Actor
delete_actor(name="ActorName")

### 生成物理Actor
spawn_physics_blueprint_actor(
    name="PhysicsCube",
    mesh_path="/Engine/BasicShapes/Cube.Cube",
    location=[0, 0, 500],
    mass=10.0,
    simulate_physics=True,
    color=[1.0, 0.0, 0.0, 1.0]  # 红色
)
"""
    
    def format_tool_call(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        格式化工具调用以适应ChatGLM的输出格式
        
        Args:
            tool_name: 工具名称
            params: 参数字典
        
        Returns:
            格式化后的工具调用
        """
        return {
            "name": tool_name,
            "arguments": params,
            "type": "function"
        }
    
    def parse_response(self, response: str) -> Dict[str, Any]:
        """
        解析ChatGLM的响应，提取工具调用
        
        Args:
            response: ChatGLM的原始响应文本
        
        Returns:
            解析后的结构化数据
        """
        result = {
            "text": response,
            "tool_calls": [],
            "has_tool_call": False
        }
        
        tool_pattern = r'(\w+)\s*\(\s*([^)]*)\s*\)'
        matches = re.findall(tool_pattern, response)
        
        for match in matches:
            tool_name = match[0]
            params_str = match[1]
            
            if tool_name in self._get_known_tools():
                params = self._parse_params(params_str)
                result["tool_calls"].append({
                    "name": tool_name,
                    "params": params
                })
                result["has_tool_call"] = True
        
        return result
    
    def _get_known_tools(self) -> set:
        """获取已知工具名称集合"""
        return {
            "create_blueprint", "compile_blueprint", "add_node", "connect_nodes",
            "create_variable", "delete_node", "set_node_property",
            "create_function", "add_function_input", "add_function_output",
            "delete_function", "rename_function",
            "get_actors_in_level", "find_actors_by_name", "delete_actor",
            "set_actor_transform", "spawn_physics_blueprint_actor",
            "create_town", "create_castle_fortress", "create_maze",
            "construct_house", "construct_mansion", "create_tower",
            "create_pyramid", "create_wall", "create_arch", "create_staircase",
            "create_suspension_bridge", "create_aqueduct",
            "read_blueprint_content", "analyze_blueprint_graph",
            "get_blueprint_variable_details", "get_blueprint_function_details",
            "get_available_materials", "apply_material_to_actor",
            "apply_material_to_blueprint", "set_mesh_material_color",
            "add_component_to_blueprint", "set_static_mesh_properties",
            "set_physics_properties", "set_blueprint_variable_properties",
            "add_event_node"
        }
    
    def _parse_params(self, params_str: str) -> Dict[str, Any]:
        """解析参数字符串"""
        params = {}
        
        param_pattern = r'(\w+)\s*=\s*([^,)]+)'
        matches = re.findall(param_pattern, params_str)
        
        for key, value in matches:
            value = value.strip()
            
            if value.startswith('"') or value.startswith("'"):
                params[key] = value[1:-1]
            elif value.startswith('['):
                try:
                    import json
                    params[key] = json.loads(value)
                except:
                    params[key] = value
            elif value.lower() == 'true':
                params[key] = True
            elif value.lower() == 'false':
                params[key] = False
            elif '.' in value:
                try:
                    params[key] = float(value)
                except:
                    params[key] = value
            else:
                try:
                    params[key] = int(value)
                except:
                    params[key] = value
        
        return params
    
    def optimize_blueprint_request(self, description: str) -> str:
        """
        优化Blueprint创建请求的描述
        
        Args:
            description: 用户的原始描述
        
        Returns:
            优化后的结构化描述
        """
        optimized = f"""
请根据以下描述创建Blueprint逻辑：

用户描述：{description}

建议步骤：
1. 创建Blueprint类
2. 添加必要的变量
3. 添加事件节点（如BeginPlay）
4. 添加功能节点
5. 连接节点
6. 编译Blueprint

请逐步执行，每次调用一个工具。
"""
        return optimized
    
    def get_error_recovery_suggestion(self, error: str, context: Dict[str, Any]) -> str:
        """
        根据错误类型提供恢复建议
        
        Args:
            error: 错误信息
            context: 上下文信息
        
        Returns:
            恢复建议
        """
        error_lower = error.lower()
        
        if "blueprint not found" in error_lower:
            return "Blueprint未找到。请先使用create_blueprint创建Blueprint。"
        elif "node not found" in error_lower:
            return "节点未找到。请检查节点ID是否正确，或使用read_blueprint_content查看Blueprint内容。"
        elif "variable not found" in error_lower or "variable already exists" in error_lower:
            return "变量问题。请使用get_blueprint_variable_details检查现有变量。"
        elif "connection" in error_lower:
            return "连接失败。请检查节点ID和引脚名称是否正确。"
        elif "compile" in error_lower:
            return "编译失败。请检查节点连接是否完整，变量类型是否匹配。"
        elif "timeout" in error_lower:
            return "操作超时。请检查Unreal Engine是否正在运行，MCP服务器是否已启动。"
        elif "connection refused" in error_lower:
            return "连接被拒绝。请确保Unreal Engine已启动且MCP插件已加载。"
        
        return f"遇到错误：{error}。请检查参数是否正确，或尝试简化操作步骤。"


def create_chatglm_optimized_prompt(user_request: str, task_type: str = "general") -> str:
    """
    创建针对ChatGLM优化的提示词
    
    Args:
        user_request: 用户请求
        task_type: 任务类型
    
    Returns:
        优化后的完整提示词
    """
    optimizer = ChatGLMOptimizer()
    system_prompt = optimizer.get_optimized_system_prompt(task_type)
    
    return f"""{system_prompt}

---

用户请求：{user_request}

请分析用户请求，选择合适的工具执行操作。每次只调用一个工具，等待结果后再继续下一步。"""


def get_blueprint_workflow_guide(blueprint_type: str) -> str:
    """
    获取特定类型Blueprint的工作流指南
    
    Args:
        blueprint_type: Blueprint类型
            - "character": 角色Blueprint
            - "weapon": 武器Blueprint
            - "vehicle": 载具Blueprint
            - "pickup": 可拾取物品
            - "trigger": 触发器
            - "ai": AI控制器
    
    Returns:
        工作流指南
    """
    guides = {
        "character": """
## 角色Blueprint工作流

1. 创建Blueprint (parent_class="Character")
2. 添加组件：
   - add_component_to_blueprint(blueprint_name, "CameraComponent", "Camera")
   - add_component_to_blueprint(blueprint_name, "SpringArmComponent", "SpringArm")
3. 添加变量：
   - create_variable(blueprint_name, "Health", "float", 100.0)
   - create_variable(blueprint_name, "Speed", "float", 600.0)
4. 添加输入事件和移动逻辑
5. 编译Blueprint
""",
        "weapon": """
## 武器Blueprint工作流

1. 创建Blueprint (parent_class="Actor")
2. 添加组件：
   - add_component_to_blueprint(blueprint_name, "StaticMeshComponent", "WeaponMesh")
3. 添加变量：
   - create_variable(blueprint_name, "Damage", "float", 10.0)
   - create_variable(blueprint_name, "FireRate", "float", 0.5)
   - create_variable(blueprint_name, "Ammo", "int", 30)
4. 添加射击逻辑
5. 编译Blueprint
""",
        "trigger": """
## 触发器Blueprint工作流

1. 创建Blueprint (parent_class="Actor")
2. 添加组件：
   - add_component_to_blueprint(blueprint_name, "BoxComponent", "TriggerBox")
3. 添加变量：
   - create_variable(blueprint_name, "bIsTriggered", "bool", False)
4. 添加重叠事件：
   - add_node(blueprint_name, "Event", event_type="ActorBeginOverlap")
   - add_node(blueprint_name, "Event", event_type="ActorEndOverlap")
5. 编译Blueprint
"""
    }
    
    return guides.get(blueprint_type, "暂无此类型Blueprint的工作流指南。")
