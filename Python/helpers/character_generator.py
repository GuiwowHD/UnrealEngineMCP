"""
Character Blueprint Generator for Unreal Engine MCP

Automatically creates complete character blueprints with:
- Skeletal mesh setup
- Movement components
- Camera system
- Input handling
- Animation integration
- Character states
- Combat system (optional)
- Inventory system (optional)
"""

import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("CharacterGenerator")

class CharacterType(Enum):
    PLAYER = "Player"
    NPC = "NPC"
    ENEMY = "Enemy"
    BOSS = "Boss"
    COMPANION = "Companion"
    MOUNT = "Mount"

class MovementType(Enum):
    THIRD_PERSON = "ThirdPerson"
    FIRST_PERSON = "FirstPerson"
    TOP_DOWN = "TopDown"
    SIDE_SCROLLER = "SideScroller"
    FLYING = "Flying"
    VEHICLE = "Vehicle"

@dataclass
class CharacterConfig:
    """Configuration for character blueprint generation"""
    name: str
    character_type: CharacterType = CharacterType.PLAYER
    movement_type: MovementType = MovementType.THIRD_PERSON
    
    # Assets
    skeletal_mesh_path: Optional[str] = None
    animation_blueprint_path: Optional[str] = None
    
    # Movement settings
    walk_speed: float = 600.0
    run_speed: float = 900.0
    jump_height: float = 420.0
    gravity_scale: float = 1.0
    rotation_rate: float = 540.0
    
    # Camera settings (for third person)
    camera_arm_length: float = 300.0
    camera_height: float = 50.0
    
    # Features
    enable_combat: bool = False
    enable_inventory: bool = False
    enable_health_system: bool = True
    enable_stamina_system: bool = False
    enable_interaction: bool = True
    
    # Stats
    max_health: float = 100.0
    max_stamina: float = 100.0
    attack_damage: float = 10.0
    
    # Tags
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "character_type": self.character_type.value,
            "movement_type": self.movement_type.value,
            "skeletal_mesh_path": self.skeletal_mesh_path,
            "animation_blueprint_path": self.animation_blueprint_path,
            "walk_speed": self.walk_speed,
            "run_speed": self.run_speed,
            "jump_height": self.jump_height,
            "gravity_scale": self.gravity_scale,
            "rotation_rate": self.rotation_rate,
            "camera_arm_length": self.camera_arm_length,
            "camera_height": self.camera_height,
            "enable_combat": self.enable_combat,
            "enable_inventory": self.enable_inventory,
            "enable_health_system": self.enable_health_system,
            "enable_stamina_system": self.enable_stamina_system,
            "enable_interaction": self.enable_interaction,
            "max_health": self.max_health,
            "max_stamina": self.max_stamina,
            "attack_damage": self.attack_damage,
            "tags": self.tags
        }

class CharacterBlueprintGenerator:
    """
    Generates complete character blueprints for Unreal Engine.
    
    This class handles:
    - Blueprint creation and setup
    - Component addition (mesh, camera, movement)
    - Variable creation (stats, states)
    - Event graph construction
    - Animation integration
    - Input binding
    """
    
    def __init__(self, unreal_connection):
        self.unreal = unreal_connection
        self._created_blueprints: Dict[str, Any] = {}
    
    def create_character(self, config: CharacterConfig) -> Dict[str, Any]:
        """
        Create a complete character blueprint from configuration.
        
        Args:
            config: Character configuration
        
        Returns:
            Result dictionary with blueprint info
        """
        results = {
            "success": True,
            "blueprint_name": config.name,
            "steps": [],
            "errors": []
        }
        
        try:
            # Step 1: Create the blueprint
            logger.info(f"Creating character blueprint: {config.name}")
            step_result = self._create_blueprint(config)
            results["steps"].append(("create_blueprint", step_result))
            if not step_result.get("success"):
                results["errors"].append(f"Failed to create blueprint: {step_result.get('error')}")
                results["success"] = False
                return results
            
            # Step 2: Add skeletal mesh component
            if config.skeletal_mesh_path:
                logger.info("Adding skeletal mesh component...")
                step_result = self._add_skeletal_mesh(config)
                results["steps"].append(("add_skeletal_mesh", step_result))
            
            # Step 3: Add camera system (for player characters)
            if config.character_type == CharacterType.PLAYER:
                logger.info("Setting up camera system...")
                step_result = self._setup_camera(config)
                results["steps"].append(("setup_camera", step_result))
            
            # Step 4: Create variables
            logger.info("Creating character variables...")
            step_result = self._create_variables(config)
            results["steps"].append(("create_variables", step_result))
            
            # Step 5: Setup movement
            logger.info("Setting up movement system...")
            step_result = self._setup_movement(config)
            results["steps"].append(("setup_movement", step_result))
            
            # Step 6: Setup input (for player characters)
            if config.character_type == CharacterType.PLAYER:
                logger.info("Setting up input handling...")
                step_result = self._setup_input(config)
                results["steps"].append(("setup_input", step_result))
            
            # Step 7: Setup animation
            if config.animation_blueprint_path:
                logger.info("Setting up animation blueprint...")
                step_result = self._setup_animation(config)
                results["steps"].append(("setup_animation", step_result))
            
            # Step 8: Setup health system
            if config.enable_health_system:
                logger.info("Setting up health system...")
                step_result = self._setup_health_system(config)
                results["steps"].append(("setup_health", step_result))
            
            # Step 9: Setup stamina system
            if config.enable_stamina_system:
                logger.info("Setting up stamina system...")
                step_result = self._setup_stamina_system(config)
                results["steps"].append(("setup_stamina", step_result))
            
            # Step 10: Setup combat system
            if config.enable_combat:
                logger.info("Setting up combat system...")
                step_result = self._setup_combat(config)
                results["steps"].append(("setup_combat", step_result))
            
            # Step 11: Setup interaction
            if config.enable_interaction:
                logger.info("Setting up interaction system...")
                step_result = self._setup_interaction(config)
                results["steps"].append(("setup_interaction", step_result))
            
            # Step 12: Compile
            logger.info("Compiling blueprint...")
            step_result = self._compile_blueprint(config)
            results["steps"].append(("compile", step_result))
            
            self._created_blueprints[config.name] = config
            
        except Exception as e:
            logger.error(f"Error creating character: {e}")
            results["success"] = False
            results["errors"].append(str(e))
        
        return results
    
    def _create_blueprint(self, config: CharacterConfig) -> Dict[str, Any]:
        """Create the base character blueprint"""
        response = self.unreal.send_command("create_blueprint", {
            "name": config.name,
            "parent_class": "Character",
            "path": "/Game/Blueprints/Characters"
        })
        return response or {"success": False, "error": "No response"}
    
    def _add_skeletal_mesh(self, config: CharacterConfig) -> Dict[str, Any]:
        """Add skeletal mesh to the character"""
        response = self.unreal.send_command("set_character_mesh", {
            "blueprint_name": config.name,
            "skeletal_mesh_path": config.skeletal_mesh_path
        })
        return response or {"success": False, "error": "No response"}
    
    def _setup_camera(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup camera system for third/first person"""
        results = []
        
        # Add camera boom
        response = self.unreal.send_command("add_component_to_blueprint", {
            "blueprint_name": config.name,
            "component_type": "SpringArmComponent",
            "component_name": "CameraBoom",
            "attach_to": "CapsuleComponent"
        })
        results.append(("add_camera_boom", response))
        
        # Configure camera boom
        response = self.unreal.send_command("set_component_property", {
            "blueprint_name": config.name,
            "component_name": "CameraBoom",
            "property_name": "TargetArmLength",
            "property_value": config.camera_arm_length
        })
        results.append(("set_arm_length", response))
        
        # Add camera
        response = self.unreal.send_command("add_component_to_blueprint", {
            "blueprint_name": config.name,
            "component_type": "CameraComponent",
            "component_name": "FollowCamera",
            "attach_to": "CameraBoom"
        })
        results.append(("add_camera", response))
        
        return {"success": True, "details": results}
    
    def _create_variables(self, config: CharacterConfig) -> Dict[str, Any]:
        """Create all character variables"""
        results = []
        
        variables = [
            ("Health", "float", config.max_health),
            ("MaxHealth", "float", config.max_health),
            ("bIsDead", "bool", False),
            ("WalkSpeed", "float", config.walk_speed),
            ("RunSpeed", "float", config.run_speed),
            ("bIsRunning", "bool", False),
        ]
        
        if config.enable_stamina_system:
            variables.extend([
                ("Stamina", "float", config.max_stamina),
                ("MaxStamina", "float", config.max_stamina),
                ("StaminaRegenRate", "float", 10.0),
            ])
        
        if config.enable_combat:
            variables.extend([
                ("AttackDamage", "float", config.attack_damage),
                ("bIsAttacking", "bool", False),
                ("bCanAttack", "bool", True),
                ("AttackCooldown", "float", 1.0),
            ])
        
        if config.enable_interaction:
            variables.extend([
                ("InteractionRange", "float", 200.0),
                ("CurrentInteractable", "object", None),
            ])
        
        for var_name, var_type, default_value in variables:
            response = self.unreal.send_command("create_variable", {
                "blueprint_name": config.name,
                "variable_name": var_name,
                "variable_type": var_type,
                "default_value": default_value
            })
            results.append((var_name, response))
        
        return {"success": True, "variables_created": len(results)}
    
    def _setup_movement(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup character movement parameters"""
        results = []
        
        movement_settings = {
            "MaxWalkSpeed": config.walk_speed,
            "MaxWalkSpeedCrouched": config.walk_speed * 0.5,
            "JumpZVelocity": config.jump_height,
            "GravityScale": config.gravity_scale,
            "RotationRate": {"Pitch": 0, "Yaw": config.rotation_rate, "Roll": 0},
            "bOrientRotationToMovement": True,
            "bUseControllerRotationYaw": False,
        }
        
        for prop_name, prop_value in movement_settings.items():
            response = self.unreal.send_command("set_character_movement_property", {
                "blueprint_name": config.name,
                "property_name": prop_name,
                "property_value": prop_value
            })
            results.append((prop_name, response))
        
        return {"success": True, "settings_applied": len(results)}
    
    def _setup_input(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup input handling for movement and actions"""
        results = []
        
        # Add BeginPlay event
        response = self.unreal.send_command("add_event_node", {
            "blueprint_name": config.name,
            "event_type": "BeginPlay",
            "event_name": "BeginPlay",
            "pos_x": 0,
            "pos_y": 0
        })
        results.append(("begin_play", response))
        
        # Add Move input
        response = self.unreal.send_command("add_input_action_node", {
            "blueprint_name": config.name,
            "action_name": "Move",
            "pos_x": 0,
            "pos_y": 200
        })
        results.append(("move_input", response))
        
        # Add Jump input
        response = self.unreal.send_command("add_input_action_node", {
            "blueprint_name": config.name,
            "action_name": "Jump",
            "pos_x": 0,
            "pos_y": 400
        })
        results.append(("jump_input", response))
        
        # Add Look input
        response = self.unreal.send_command("add_input_axis_node", {
            "blueprint_name": config.name,
            "axis_name": "Look",
            "pos_x": 0,
            "pos_y": 600
        })
        results.append(("look_input", response))
        
        return {"success": True, "inputs_added": len(results)}
    
    def _setup_animation(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup animation blueprint"""
        response = self.unreal.send_command("set_animation_blueprint", {
            "blueprint_name": config.name,
            "anim_blueprint_path": config.animation_blueprint_path
        })
        return response or {"success": False, "error": "No response"}
    
    def _setup_health_system(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup health system with damage and death handling"""
        results = []
        
        # Add TakeDamage function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "TakeDamage",
            "inputs": [
                {"name": "DamageAmount", "type": "float"},
                {"name": "DamageType", "type": "class"},
                {"name": "InstigatedBy", "type": "object"},
                {"name": "DamageCauser", "type": "object"}
            ],
            "outputs": [
                {"name": "ReturnValue", "type": "float"}
            ]
        })
        results.append(("take_damage_function", response))
        
        # Add OnDeath function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "OnDeath",
            "inputs": [],
            "outputs": []
        })
        results.append(("on_death_function", response))
        
        # Add Heal function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "Heal",
            "inputs": [
                {"name": "HealAmount", "type": "float"}
            ],
            "outputs": []
        })
        results.append(("heal_function", response))
        
        return {"success": True, "functions_created": len(results)}
    
    def _setup_stamina_system(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup stamina system with regeneration"""
        results = []
        
        # Add UseStamina function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "UseStamina",
            "inputs": [
                {"name": "Amount", "type": "float"}
            ],
            "outputs": [
                {"name": "Success", "type": "bool"}
            ]
        })
        results.append(("use_stamina_function", response))
        
        # Add RegenerateStamina function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "RegenerateStamina",
            "inputs": [
                {"name": "DeltaTime", "type": "float"}
            ],
            "outputs": []
        })
        results.append(("regen_stamina_function", response))
        
        return {"success": True, "functions_created": len(results)}
    
    def _setup_combat(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup combat system"""
        results = []
        
        # Add Attack function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "Attack",
            "inputs": [],
            "outputs": []
        })
        results.append(("attack_function", response))
        
        # Add PerformAttack function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "PerformAttack",
            "inputs": [],
            "outputs": []
        })
        results.append(("perform_attack_function", response))
        
        # Add OnAttackHit function (for animation notify)
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "OnAttackHit",
            "inputs": [],
            "outputs": []
        })
        results.append(("on_attack_hit_function", response))
        
        return {"success": True, "functions_created": len(results)}
    
    def _setup_interaction(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup interaction system"""
        results = []
        
        # Add Interact function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "Interact",
            "inputs": [],
            "outputs": []
        })
        results.append(("interact_function", response))
        
        # Add CheckForInteractables function
        response = self.unreal.send_command("create_function", {
            "blueprint_name": config.name,
            "function_name": "CheckForInteractables",
            "inputs": [],
            "outputs": []
        })
        results.append(("check_interactables_function", response))
        
        return {"success": True, "functions_created": len(results)}
    
    def _compile_blueprint(self, config: CharacterConfig) -> Dict[str, Any]:
        """Compile the blueprint"""
        response = self.unreal.send_command("compile_blueprint", {
            "blueprint_name": config.name
        })
        return response or {"success": False, "error": "No response"}
    
    def create_ai_character(self, config: CharacterConfig) -> Dict[str, Any]:
        """Create an AI-controlled character with behavior"""
        results = self.create_character(config)
        
        if results["success"]:
            # Add AI controller
            ai_result = self._setup_ai_controller(config)
            results["steps"].append(("setup_ai", ai_result))
        
        return results
    
    def _setup_ai_controller(self, config: CharacterConfig) -> Dict[str, Any]:
        """Setup AI controller and behavior tree"""
        results = []
        
        # Add AI controller reference
        response = self.unreal.send_command("create_variable", {
            "blueprint_name": config.name,
            "variable_name": "AIControllerRef",
            "variable_type": "object",
            "default_value": None
        })
        results.append(("ai_controller_var", response))
        
        # Add patrol variables
        response = self.unreal.send_command("create_variable", {
            "blueprint_name": config.name,
            "variable_name": "PatrolPoints",
            "variable_type": "array",
            "default_value": []
        })
        results.append(("patrol_points_var", response))
        
        response = self.unreal.send_command("create_variable", {
            "blueprint_name": config.name,
            "variable_name": "CurrentPatrolIndex",
            "variable_type": "int",
            "default_value": 0
        })
        results.append(("patrol_index_var", response))
        
        return {"success": True, "ai_setup": results}


def create_player_character(
    unreal_connection,
    name: str,
    skeletal_mesh_path: str,
    animation_blueprint_path: Optional[str] = None,
    movement_type: str = "ThirdPerson",
    **kwargs
) -> Dict[str, Any]:
    """
    Convenience function to create a player character.
    
    Args:
        unreal_connection: Connection to Unreal
        name: Character name
        skeletal_mesh_path: Path to skeletal mesh
        animation_blueprint_path: Optional animation blueprint
        movement_type: "ThirdPerson" or "FirstPerson"
        **kwargs: Additional configuration options
    
    Returns:
        Result dictionary
    """
    config = CharacterConfig(
        name=name,
        character_type=CharacterType.PLAYER,
        movement_type=MovementType(movement_type),
        skeletal_mesh_path=skeletal_mesh_path,
        animation_blueprint_path=animation_blueprint_path,
        **kwargs
    )
    
    generator = CharacterBlueprintGenerator(unreal_connection)
    return generator.create_character(config)


def create_npc_character(
    unreal_connection,
    name: str,
    skeletal_mesh_path: str,
    animation_blueprint_path: Optional[str] = None,
    enable_ai: bool = True,
    **kwargs
) -> Dict[str, Any]:
    """
    Convenience function to create an NPC character.
    
    Args:
        unreal_connection: Connection to Unreal
        name: Character name
        skeletal_mesh_path: Path to skeletal mesh
        animation_blueprint_path: Optional animation blueprint
        enable_ai: Whether to add AI behavior
        **kwargs: Additional configuration options
    
    Returns:
        Result dictionary
    """
    config = CharacterConfig(
        name=name,
        character_type=CharacterType.NPC,
        skeletal_mesh_path=skeletal_mesh_path,
        animation_blueprint_path=animation_blueprint_path,
        enable_combat=False,
        **kwargs
    )
    
    generator = CharacterBlueprintGenerator(unreal_connection)
    if enable_ai:
        return generator.create_ai_character(config)
    return generator.create_character(config)


def create_enemy_character(
    unreal_connection,
    name: str,
    skeletal_mesh_path: str,
    animation_blueprint_path: Optional[str] = None,
    max_health: float = 50.0,
    attack_damage: float = 10.0,
    **kwargs
) -> Dict[str, Any]:
    """
    Convenience function to create an enemy character.
    
    Args:
        unreal_connection: Connection to Unreal
        name: Character name
        skeletal_mesh_path: Path to skeletal mesh
        animation_blueprint_path: Optional animation blueprint
        max_health: Enemy health
        attack_damage: Enemy attack damage
        **kwargs: Additional configuration options
    
    Returns:
        Result dictionary
    """
    config = CharacterConfig(
        name=name,
        character_type=CharacterType.ENEMY,
        skeletal_mesh_path=skeletal_mesh_path,
        animation_blueprint_path=animation_blueprint_path,
        enable_combat=True,
        enable_health_system=True,
        max_health=max_health,
        attack_damage=attack_damage,
        **kwargs
    )
    
    generator = CharacterBlueprintGenerator(unreal_connection)
    return generator.create_ai_character(config)
