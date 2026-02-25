"""
Extended Node Manager for UE5.7+

This module provides additional Blueprint node types beyond the core set,
optimized for ChatGLM and other AI models.

Extended Node Categories:
- Math Operations: Add, Subtract, Multiply, Divide, Clamp, Lerp, Random, etc.
- String Operations: Concat, Length, Contains, Replace, Split, Format, etc.
- Array Operations: Add, Remove, Get, Length, Clear, Contains, Find, etc.
- Map Operations: Add, Remove, Find, Contains, Keys, Values, etc.
- Set Operations: Add, Remove, Contains, Length, Clear, ToArray
- Flow Control: ForEachLoop, ForLoop, WhileLoop, DoOnce, DoN, FlipFlop, Gate
- Delay/Timing: Delay, RetriggerableDelay, SetTimer, ClearTimer
- Actor/Component: GetOwner, GetComponentByClass, GetActorLocation, etc.
- Physics: AddImpulse, AddForce, SetSimulatePhysics, etc.
- UI/UMG: CreateWidget, AddToViewport, SetVisibility, etc.
- Audio: PlaySoundAtLocation, PlaySoundAttached, etc.
- Animation: PlayMontage, StopMontage, GetAnimInstance, etc.
- AI/BehaviorTree: RunBehaviorTree, GetBlackboard, SetBlackboardValue, etc.
- GameplayTags: HasTag, AddTag, RemoveTag, GetAllTags
- Utility: BreakVector, MakeVector, BreakRotator, MakeRotator, IsValid, etc.
"""

import json
import logging
from typing import Dict, Any, Optional, List

logger = logging.getLogger("ExtendedNodeManager")

EXTENDED_NODE_TYPES = {
    "math": [
        "MathAdd", "MathSubtract", "MathMultiply", "MathDivide",
        "MathModulo", "MathPower", "MathSqrt", "MathAbs",
        "MathClamp", "MathMin", "MathMax", "MathLerp",
        "MathRandomFloat", "MathRandomInteger",
        "MathSin", "MathCos", "MathTan"
    ],
    "string": [
        "StringConcat", "StringLength", "StringContains",
        "StringStartsWith", "StringEndsWith", "StringReplace",
        "StringSplit", "StringToUpper", "StringToLower",
        "StringTrim", "StringFormat"
    ],
    "array": [
        "ArrayAdd", "ArrayRemove", "ArrayRemoveAtIndex",
        "ArrayGet", "ArrayLength", "ArrayClear",
        "ArrayContains", "ArrayFind", "ArrayInsert",
        "ArrayResize", "ArrayLastIndex", "ArrayIsValidIndex"
    ],
    "map": [
        "MapAdd", "MapRemove", "MapFind", "MapContains",
        "MapKeys", "MapValues", "MapLength", "MapClear"
    ],
    "set": [
        "SetAdd", "SetRemove", "SetContains",
        "SetLength", "SetClear", "SetToArray"
    ],
    "flow_control": [
        "ForEachLoop", "ForEachLoopWithBreak", "ForLoop", "WhileLoop",
        "DoOnce", "DoN", "FlipFlop", "Gate", "MultiGate"
    ],
    "delay_timing": [
        "Delay", "RetriggerableDelay", "SetTimerByEvent",
        "SetTimerByFunction", "ClearTimer", "GetGameTime", "GetDeltaTime"
    ],
    "network": [
        "ReplicationNotify", "MulticastDelegate", "BindDelegate",
        "UnbindDelegate", "BroadcastDelegate", "IsServer",
        "IsClient", "HasAuthority", "SwitchHasAuthority"
    ],
    "input": [
        "InputAction", "InputAxis", "InputTouch",
        "EnhancedInputAction", "InputMappingContext"
    ],
    "actor_component": [
        "GetOwner", "GetComponentByClass", "GetAllActorsOfClass",
        "GetActorLocation", "GetActorRotation",
        "SetActorLocation", "SetActorRotation",
        "LineTrace", "SphereTrace", "OverlapActors"
    ],
    "physics": [
        "AddImpulse", "AddForce", "SetSimulatePhysics",
        "SetPhysicsLinearVelocity", "SetPhysicsAngularVelocity",
        "GetPhysicsLinearVelocity", "GetPhysicsAngularVelocity"
    ],
    "ui_umg": [
        "CreateWidget", "AddToViewport", "RemoveFromParent",
        "SetVisibility", "SetText", "GetText", "BindWidgetEvent"
    ],
    "audio": [
        "PlaySoundAtLocation", "PlaySoundAttached",
        "StopSound", "SetSoundVolume"
    ],
    "animation": [
        "PlayMontage", "StopMontage", "GetAnimInstance", "SetAnimBlueprint"
    ],
    "ai": [
        "RunBehaviorTree", "GetBlackboard", "SetBlackboardValue",
        "GetBlackboardValue", "AI_MoveTo"
    ],
    "gameplay_tags": [
        "HasTag", "AddTag", "RemoveTag", "GetAllTags"
    ],
    "utility": [
        "BreakStruct", "MakeStruct", "BreakVector", "MakeVector",
        "BreakRotator", "MakeRotator", "BreakTransform", "MakeTransform",
        "BreakColor", "MakeColor", "GetType", "IsValid",
        "SoftObjectRef", "HardObjectRef", "ClassCast"
    ]
}


def get_all_extended_node_types() -> List[str]:
    """Get a flat list of all extended node types."""
    all_types = []
    for category, types in EXTENDED_NODE_TYPES.items():
        all_types.extend(types)
    return all_types


def get_node_category(node_type: str) -> Optional[str]:
    """Get the category of a node type."""
    for category, types in EXTENDED_NODE_TYPES.items():
        if node_type in types:
            return category
    return None


def add_extended_node(
    unreal_connection,
    blueprint_name: str,
    node_type: str,
    node_params: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Add an extended node type to a Blueprint graph.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint to modify
        node_type: Type of extended node to create
        node_params: Additional parameters for the node
    
    Returns:
        Dictionary containing success status and node details
    """
    if node_params is None:
        node_params = {}
    
    all_types = get_all_extended_node_types()
    if node_type not in all_types:
        return {
            "success": False,
            "error": f"Unknown extended node type: {node_type}. "
                    f"Available types: {', '.join(all_types[:10])}... and {len(all_types) - 10} more"
        }
    
    try:
        response = unreal_connection.send_command("add_extended_blueprint_node", {
            "blueprint_name": blueprint_name,
            "node_type": node_type,
            "node_params": node_params
        })
        
        if response.get("success"):
            logger.info(
                f"Successfully added extended {node_type} node to {blueprint_name}. "
                f"Node ID: {response.get('node_id')}"
            )
        else:
            logger.error(
                f"Failed to add extended node: {response.get('error', 'Unknown error')}"
            )
        
        return response
        
    except Exception as e:
        logger.error(f"Exception in add_extended_node: {e}")
        return {
            "success": False,
            "error": str(e)
        }


def add_math_node(
    unreal_connection,
    blueprint_name: str,
    operation: str,
    pin_type: str = "float",
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Convenience function to add a math operation node.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        operation: Math operation (Add, Subtract, Multiply, Divide, etc.)
        pin_type: Type of pins (int, float, vector)
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    node_type = f"Math{operation}"
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        node_type,
        {
            "pos_x": pos_x,
            "pos_y": pos_y,
            "pin_type": pin_type
        }
    )


def add_delay_node(
    unreal_connection,
    blueprint_name: str,
    duration: float = 1.0,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add a Delay node.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        duration: Delay duration in seconds
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "Delay",
        {
            "pos_x": pos_x,
            "pos_y": pos_y,
            "duration": duration
        }
    )


def add_for_each_loop_node(
    unreal_connection,
    blueprint_name: str,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add a ForEachLoop node for iterating over arrays.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "ForEachLoop",
        {
            "pos_x": pos_x,
            "pos_y": pos_y
        }
    )


def add_make_vector_node(
    unreal_connection,
    blueprint_name: str,
    x: float = 0.0,
    y: float = 0.0,
    z: float = 0.0,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add a MakeVector node to create a vector from X, Y, Z components.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        x: X component
        y: Y component
        z: Z component
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "MakeVector",
        {
            "pos_x": pos_x,
            "pos_y": pos_y,
            "x": x,
            "y": y,
            "z": z
        }
    )


def add_break_vector_node(
    unreal_connection,
    blueprint_name: str,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add a BreakVector node to extract X, Y, Z from a vector.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "BreakVector",
        {
            "pos_x": pos_x,
            "pos_y": pos_y
        }
    )


def add_get_actor_location_node(
    unreal_connection,
    blueprint_name: str,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add a GetActorLocation node.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "GetActorLocation",
        {
            "pos_x": pos_x,
            "pos_y": pos_y
        }
    )


def add_is_valid_node(
    unreal_connection,
    blueprint_name: str,
    pos_x: float = 0,
    pos_y: float = 0
) -> Dict[str, Any]:
    """
    Add an IsValid node to check if an object reference is valid.
    
    Args:
        unreal_connection: Connection to Unreal Engine
        blueprint_name: Name of the Blueprint
        pos_x: X position in graph
        pos_y: Y position in graph
    
    Returns:
        Dictionary containing node_id and status
    """
    return add_extended_node(
        unreal_connection,
        blueprint_name,
        "IsValid",
        {
            "pos_x": pos_x,
            "pos_y": pos_y
        }
    )


def get_extended_node_documentation() -> str:
    """
    Get documentation for all extended node types.
    
    Returns:
        Markdown documentation string
    """
    doc = """# Extended Blueprint Node Types

This document describes the extended node types available in Unreal MCP.

## Math Operations

| Node | Description | Parameters |
|------|-------------|------------|
| MathAdd | Addition (A + B) | pin_type: int/float/vector |
| MathSubtract | Subtraction (A - B) | pin_type: int/float/vector |
| MathMultiply | Multiplication (A * B) | pin_type: int/float/vector |
| MathDivide | Division (A / B) | pin_type: int/float |
| MathClamp | Clamp value to range | min, max |
| MathLerp | Linear interpolation | A, B, Alpha |
| MathRandomFloat | Random float in range | min, max |
| MathRandomInteger | Random integer in range | min, max |
| MathMin | Minimum of two values | A, B |
| MathMax | Maximum of two values | A, B |
| MathAbs | Absolute value | value |
| MathSin | Sine (radians) | angle |
| MathCos | Cosine (radians) | angle |
| MathTan | Tangent (radians) | angle |

## String Operations

| Node | Description |
|------|-------------|
| StringConcat | Concatenate two strings |
| StringLength | Get string length |
| StringContains | Check if string contains substring |
| StringStartsWith | Check if string starts with prefix |
| StringEndsWith | Check if string ends with suffix |
| StringReplace | Replace occurrences in string |
| StringSplit | Split string by delimiter |
| StringToUpper | Convert to uppercase |
| StringToLower | Convert to lowercase |
| StringTrim | Remove leading/trailing whitespace |
| StringFormat | Format string with arguments |

## Array Operations

| Node | Description |
|------|-------------|
| ArrayAdd | Add element to array |
| ArrayRemove | Remove element from array |
| ArrayRemoveAtIndex | Remove element at index |
| ArrayGet | Get element at index |
| ArrayLength | Get array length |
| ArrayClear | Clear all elements |
| ArrayContains | Check if element exists |
| ArrayFind | Find index of element |
| ArrayInsert | Insert element at index |
| ArrayResize | Resize array |
| ArrayLastIndex | Get last valid index |
| ArrayIsValidIndex | Check if index is valid |

## Flow Control

| Node | Description |
|------|-------------|
| ForEachLoop | Iterate over array |
| ForEachLoopWithBreak | Iterate with break option |
| ForLoop | Loop from A to B |
| WhileLoop | Loop while condition is true |
| DoOnce | Execute only once |
| DoN | Execute N times |
| FlipFlop | Toggle between A and B |
| Gate | Control execution flow |
| MultiGate | Sequential output gate |

## Delay/Timing

| Node | Description |
|------|-------------|
| Delay | Wait for duration |
| RetriggerableDelay | Resettable delay |
| SetTimerByEvent | Set timer with event |
| SetTimerByFunction | Set timer with function |
| ClearTimer | Clear active timer |
| GetGameTime | Get elapsed game time |
| GetDeltaTime | Get frame delta time |

## Actor/Component

| Node | Description |
|------|-------------|
| GetOwner | Get owning actor |
| GetComponentByClass | Get component by type |
| GetAllActorsOfClass | Get all actors of class |
| GetActorLocation | Get actor world location |
| GetActorRotation | Get actor world rotation |
| SetActorLocation | Set actor world location |
| SetActorRotation | Set actor world rotation |
| LineTrace | Line trace for collision |
| SphereTrace | Sphere trace for collision |

## Utility

| Node | Description |
|------|-------------|
| BreakVector | Extract X, Y, Z from vector |
| MakeVector | Create vector from X, Y, Z |
| BreakRotator | Extract Roll, Pitch, Yaw |
| MakeRotator | Create rotator from angles |
| BreakTransform | Extract location, rotation, scale |
| MakeTransform | Create transform |
| BreakColor | Extract R, G, B, A |
| MakeColor | Create linear color |
| IsValid | Check if object is valid |
| GetType | Get object type |
"""
    return doc
