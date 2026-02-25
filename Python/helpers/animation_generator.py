"""
Animation Blueprint Generator for Unreal Engine MCP

Automatically creates animation blueprints with:
- State machines
- Animation states (Idle, Walk, Run, Jump, Attack, Death, etc.)
- Transition rules
- Blend spaces
- Animation notifies
- Play rate control
- Root motion settings
"""

import json
import logging
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("AnimationGenerator")

class AnimationState(Enum):
    IDLE = "Idle"
    WALK = "Walk"
    RUN = "Run"
    JUMP = "Jump"
    FALL = "Fall"
    LAND = "Land"
    ATTACK = "Attack"
    HIT = "Hit"
    DEATH = "Death"
    CROUCH = "Crouch"
    SPRINT = "Sprint"
    DASH = "Dash"
    BLOCK = "Block"
    STUN = "Stun"
    INTERACT = "Interact"
    CUSTOM = "Custom"

class TransitionType(Enum):
    IMMEDIATE = "Immediate"
    STANDARD = "Standard"
    CROSSFADE = "Crossfade"
    BLEND = "Blend"

@dataclass
class AnimationStateConfig:
    """Configuration for a single animation state"""
    name: str
    state_type: AnimationState
    animation_sequence: str
    loop: bool = True
    play_rate: float = 1.0
    root_motion_mode: str = "IgnoreRootMotion"
    blend_in_time: float = 0.2
    blend_out_time: float = 0.2
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "state_type": self.state_type.value,
            "animation_sequence": self.animation_sequence,
            "loop": self.loop,
            "play_rate": self.play_rate,
            "root_motion_mode": self.root_motion_mode,
            "blend_in_time": self.blend_in_time,
            "blend_out_time": self.blend_out_time,
            "tags": self.tags
        }

@dataclass
class TransitionConfig:
    """Configuration for a state transition"""
    from_state: str
    to_state: str
    transition_type: TransitionType = TransitionType.STANDARD
    blend_time: float = 0.2
    duration: float = 0.2
    can_interrupt: bool = False
    logic_rule: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "from_state": self.from_state,
            "to_state": self.to_state,
            "transition_type": self.transition_type.value,
            "blend_time": self.blend_time,
            "duration": self.duration,
            "can_interrupt": self.can_interrupt,
            "logic_rule": self.logic_rule
        }

@dataclass
class AnimationBlueprintConfig:
    """Complete configuration for animation blueprint"""
    name: str
    skeleton_path: str
    parent_blueprint: Optional[str] = None
    
    # States
    states: List[AnimationStateConfig] = field(default_factory=list)
    transitions: List[TransitionConfig] = field(default_factory=list)
    
    # Settings
    enable_root_motion: bool = False
    enable_pose_watching: bool = True
    enable_save_pose_on_montage: bool = False
    max_play_rate: float = 2.0
    min_play_rate: float = 0.5
    
    # Blend spaces
    enable_blend_spaces: bool = True
    
    # Animation notifies
    notifies: List[Dict[str, Any]] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "skeleton_path": self.skeleton_path,
            "parent_blueprint": self.parent_blueprint,
            "states": [s.to_dict() for s in self.states],
            "transitions": [t.to_dict() for t in self.transitions],
            "enable_root_motion": self.enable_root_motion,
            "enable_pose_watching": self.enable_pose_watching,
            "enable_save_pose_on_montage": self.enable_save_pose_on_montage,
            "max_play_rate": self.max_play_rate,
            "min_play_rate": self.min_play_rate,
            "enable_blend_spaces": self.enable_blend_spaces,
            "notifies": self.notifies
        }

class AnimationBlueprintGenerator:
    """
    Generates complete animation blueprints with state machines.
    
    This class handles:
    - Animation blueprint creation
    - State machine setup
    - State creation
    - Transition creation
    - Blend space configuration
    - Animation notify setup
    """
    
    def __init__(self, unreal_connection):
        self.unreal = unreal_connection
        self._created_blueprints: Dict[str, Any] = {}
    
    def create_animation_blueprint(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """
        Create a complete animation blueprint from configuration.
        
        Args:
            config: Animation blueprint configuration
        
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
            # Step 1: Create animation blueprint
            logger.info(f"Creating animation blueprint: {config.name}")
            step_result = self._create_blueprint(config)
            results["steps"].append(("create_blueprint", step_result))
            if not step_result.get("success"):
                results["errors"].append(f"Failed to create blueprint: {step_result.get('error')}")
                results["success"] = False
                return results
            
            # Step 2: Create animation state machine
            logger.info("Creating animation state machine...")
            step_result = self._create_state_machine(config)
            results["steps"].append(("create_state_machine", step_result))
            
            # Step 3: Create all states
            logger.info(f"Creating {len(config.states)} animation states...")
            for state_config in config.states:
                step_result = self._create_state(config.name, state_config)
                results["steps"].append((f"create_state_{state_config.name}", step_result))
            
            # Step 4: Create all transitions
            logger.info(f"Creating {len(config.transitions)} transitions...")
            for trans_config in config.transitions:
                step_result = self._create_transition(config.name, trans_config)
                results["steps"].append((f"create_transition_{trans_config.from_state}_to_{trans_config.to_state}", step_result))
            
            # Step 5: Setup blend spaces (if enabled)
            if config.enable_blend_spaces:
                logger.info("Setting up blend spaces...")
                step_result = self._setup_blend_spaces(config)
                results["steps"].append(("setup_blend_spaces", step_result))
            
            # Step 6: Setup animation notifies
            if config.notifies:
                logger.info("Setting up animation notifies...")
                step_result = self._setup_notifies(config)
                results["steps"].append(("setup_notifies", step_result))
            
            # Step 7: Configure blueprint settings
            logger.info("Configuring blueprint settings...")
            step_result = self._configure_blueprint(config)
            results["steps"].append(("configure_blueprint", step_result))
            
            # Step 8: Compile
            logger.info("Compiling animation blueprint...")
            step_result = self._compile_blueprint(config)
            results["steps"].append(("compile", step_result))
            
            self._created_blueprints[config.name] = config
            
        except Exception as e:
            logger.error(f"Error creating animation blueprint: {e}")
            results["success"] = False
            results["errors"].append(str(e))
        
        return results
    
    def _create_blueprint(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Create the base animation blueprint"""
        response = self.unreal.send_command("create_animation_blueprint", {
            "name": config.name,
            "skeleton_path": config.skeleton_path,
            "parent_blueprint": config.parent_blueprint,
            "path": "/Game/Blueprints/Animations"
        })
        return response or {"success": False, "error": "No response"}
    
    def _create_state_machine(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Create the animation state machine"""
        response = self.unreal.send_command("create_animation_state_machine", {
            "blueprint_name": config.name
        })
        return response or {"success": False, "error": "No response"}
    
    def _create_state(self, blueprint_name: str, state_config: AnimationStateConfig) -> Dict[str, Any]:
        """Create a single animation state"""
        response = self.unreal.send_command("create_animation_state", {
            "blueprint_name": blueprint_name,
            "state_name": state_config.name,
            "state_type": state_config.state_type.value,
            "animation_sequence": state_config.animation_sequence,
            "loop": state_config.loop,
            "play_rate": state_config.play_rate,
            "root_motion_mode": state_config.root_motion_mode,
            "blend_in_time": state_config.blend_in_time,
            "blend_out_time": state_config.blend_out_time,
            "tags": state_config.tags
        })
        return response or {"success": False, "error": "No response"}
    
    def _create_transition(self, blueprint_name: str, trans_config: TransitionConfig) -> Dict[str, Any]:
        """Create a state transition"""
        response = self.unreal.send_command("create_animation_transition", {
            "blueprint_name": blueprint_name,
            "from_state": trans_config.from_state,
            "to_state": trans_config.to_state,
            "transition_type": trans_config.transition_type.value,
            "blend_time": trans_config.blend_time,
            "duration": trans_config.duration,
            "can_interrupt": trans_config.can_interrupt,
            "logic_rule": trans_config.logic_rule
        })
        return response or {"success": False, "error": "No response"}
    
    def _setup_blend_spaces(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Setup blend spaces for smooth transitions"""
        results = []
        
        # Create directional blend space (for movement)
        response = self.unreal.send_command("create_blend_space", {
            "blueprint_name": config.name,
            "blend_space_name": "DirectionalBlend",
            "blend_space_type": "Directional",
            "axis": "XY",
            "max_angle": 180.0
        })
        results.append(("directional_blend", response))
        
        # Create speed blend space (for walk/run)
        response = self.unreal.send_command("create_blend_space", {
            "blueprint_name": config.name,
            "blend_space_name": "SpeedBlend",
            "blend_space_type": "Speed",
            "min_speed": 0.0,
            "max_speed": 600.0
        })
        results.append(("speed_blend", response))
        
        return {"success": True, "blend_spaces_created": len(results)}
    
    def _setup_notifies(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Setup animation notifies for events"""
        results = []
        
        for notify_config in config.notifies:
            response = self.unreal.send_command("add_animation_notify", {
                "blueprint_name": config.name,
                "animation_sequence": notify_config.get("animation"),
                "notify_name": notify_config.get("name"),
                "notify_time": notify_config.get("time", 0.0),
                "function_name": notify_config.get("function"),
                "parameters": notify_config.get("parameters", {})
            })
            results.append((notify_config.get("name"), response))
        
        return {"success": True, "notifies_added": len(results)}
    
    def _configure_blueprint(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Configure global blueprint settings"""
        settings = {
            "enable_root_motion": config.enable_root_motion,
            "enable_pose_watching": config.enable_pose_watching,
            "enable_save_pose_on_montage": config.enable_save_pose_on_montage,
            "max_play_rate": config.max_play_rate,
            "min_play_rate": config.min_play_rate
        }
        
        for setting_name, setting_value in settings.items():
            response = self.unreal.send_command("set_animation_blueprint_setting", {
                "blueprint_name": config.name,
                "setting_name": setting_name,
                "setting_value": setting_value
            })
        
        return {"success": True, "settings_applied": len(settings)}
    
    def _compile_blueprint(self, config: AnimationBlueprintConfig) -> Dict[str, Any]:
        """Compile the animation blueprint"""
        response = self.unreal.send_command("compile_blueprint", {
            "blueprint_name": config.name
        })
        return response or {"success": False, "error": "No response"}
    
    def create_standard_character_animations(
        self,
        blueprint_name: str,
        skeleton_path: str,
        idle_anim: str,
        walk_anim: str,
        run_anim: Optional[str] = None,
        jump_anim: Optional[str] = None,
        death_anim: Optional[str] = None,
        attack_anim: Optional[str] = None
    ) -> AnimationBlueprintConfig:
        """
        Create a standard character animation blueprint configuration.
        
        Args:
            blueprint_name: Name for the animation blueprint
            skeleton_path: Path to the skeleton
            idle_anim: Idle animation sequence
            walk_anim: Walk animation sequence
            run_anim: Optional run animation sequence
            jump_anim: Jump animation sequence
            death_anim: Optional death animation sequence
            attack_anim: Optional attack animation sequence
        
        Returns:
            AnimationBlueprintConfig
        """
        states = []
        transitions = []
        
        # Create states
        states.append(AnimationStateConfig(
            name="Idle",
            state_type=AnimationState.IDLE,
            animation_sequence=idle_anim,
            loop=True
        ))
        
        states.append(AnimationStateConfig(
            name="Walk",
            state_type=AnimationState.WALK,
            animation_sequence=walk_anim,
            loop=True
        ))
        
        if run_anim:
            states.append(AnimationStateConfig(
                name="Run",
                state_type=AnimationState.RUN,
                animation_sequence=run_anim,
                loop=True
            ))
        
        states.append(AnimationStateConfig(
            name="Jump",
            state_type=AnimationState.JUMP,
            animation_sequence=jump_anim,
            loop=False
        ))
        
        if death_anim:
            states.append(AnimationStateConfig(
                name="Death",
                state_type=AnimationState.DEATH,
                animation_sequence=death_anim,
                loop=False
            ))
        
        if attack_anim:
            states.append(AnimationStateConfig(
                name="Attack",
                state_type=AnimationState.ATTACK,
                animation_sequence=attack_anim,
                loop=False
            ))
        
        # Create transitions
        transitions.append(TransitionConfig(
            from_state="Idle",
            to_state="Walk",
            blend_time=0.2
        ))
        
        transitions.append(TransitionConfig(
            from_state="Walk",
            to_state="Idle",
            blend_time=0.2
        ))
        
        if run_anim:
            transitions.append(TransitionConfig(
                from_state="Walk",
                to_state="Run",
                blend_time=0.15
            ))
            
            transitions.append(TransitionConfig(
                from_state="Run",
                to_state="Walk",
                blend_time=0.15
            ))
        
        transitions.append(TransitionConfig(
            from_state="Idle",
            to_state="Jump",
            transition_type=TransitionType.IMMEDIATE
        ))
        
        transitions.append(TransitionConfig(
            from_state="Walk",
            to_state="Jump",
            transition_type=TransitionType.IMMEDIATE
        ))
        
        if run_anim:
            transitions.append(TransitionConfig(
                from_state="Run",
                to_state="Jump",
                transition_type=TransitionType.IMMEDIATE
            ))
        
        transitions.append(TransitionConfig(
            from_state="Jump",
            to_state="Idle",
            blend_time=0.1
        ))
        
        transitions.append(TransitionConfig(
            from_state="Jump",
            to_state="Walk",
            blend_time=0.1
        ))
        
        if attack_anim:
            transitions.append(TransitionConfig(
                from_state="Idle",
                to_state="Attack",
                transition_type=TransitionType.IMMEDIATE
            ))
            
            transitions.append(TransitionConfig(
                from_state="Walk",
                to_state="Attack",
                transition_type=TransitionType.IMMEDIATE
            ))
            
            transitions.append(TransitionConfig(
                from_state="Attack",
                to_state="Idle",
                blend_time=0.1
            ))
        
        if death_anim:
            transitions.append(TransitionConfig(
                from_state="Idle",
                to_state="Death",
                transition_type=TransitionType.IMMEDIATE,
                can_interrupt=False
            ))
            
            transitions.append(TransitionConfig(
                from_state="Walk",
                to_state="Death",
                transition_type=TransitionType.IMMEDIATE,
                can_interrupt=False
            ))
        
        return AnimationBlueprintConfig(
            name=blueprint_name,
            skeleton_path=skeleton_path,
            states=states,
            transitions=transitions,
            enable_blend_spaces=True
        )
    
    def create_combat_animations(
        self,
        blueprint_name: str,
        skeleton_path: str,
        idle_anim: str,
        walk_anim: str,
        attack_anim: str,
        block_anim: str,
        hit_anim: str,
        death_anim: str
    ) -> AnimationBlueprintConfig:
        """
        Create a combat-focused animation blueprint configuration.
        
        Args:
            blueprint_name: Name for the animation blueprint
            skeleton_path: Path to the skeleton
            idle_anim: Idle animation
            walk_anim: Walk animation
            attack_anim: Attack animation
            block_anim: Block animation
            hit_anim: Hit reaction animation
            death_anim: Death animation
        
        Returns:
            AnimationBlueprintConfig
        """
        states = []
        transitions = []
        
        states.append(AnimationStateConfig(
            name="Idle",
            state_type=AnimationState.IDLE,
            animation_sequence=idle_anim,
            loop=True
        ))
        
        states.append(AnimationStateConfig(
            name="Walk",
            state_type=AnimationState.WALK,
            animation_sequence=walk_anim,
            loop=True
        ))
        
        states.append(AnimationStateConfig(
            name="Attack",
            state_type=AnimationState.ATTACK,
            animation_sequence=attack_anim,
            loop=False
        ))
        
        states.append(AnimationStateConfig(
            name="Block",
            state_type=AnimationState.BLOCK,
            animation_sequence=block_anim,
            loop=False
        ))
        
        states.append(AnimationStateConfig(
            name="Hit",
            state_type=AnimationState.HIT,
            animation_sequence=hit_anim,
            loop=False
        ))
        
        states.append(AnimationStateConfig(
            name="Death",
            state_type=AnimationState.DEATH,
            animation_sequence=death_anim,
            loop=False
        ))
        
        transitions = [
            TransitionConfig(from_state="Idle", to_state="Walk", blend_time=0.2),
            TransitionConfig(from_state="Walk", to_state="Idle", blend_time=0.2),
            TransitionConfig(from_state="Idle", to_state="Attack", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Walk", to_state="Attack", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Idle", to_state="Block", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Walk", to_state="Block", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Block", to_state="Idle", blend_time=0.1),
            TransitionConfig(from_state="Idle", to_state="Hit", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Walk", to_state="Hit", transition_type=TransitionType.IMMEDIATE),
            TransitionConfig(from_state="Hit", to_state="Idle", blend_time=0.2),
            TransitionConfig(from_state="Idle", to_state="Death", transition_type=TransitionType.IMMEDIATE, can_interrupt=False),
            TransitionConfig(from_state="Walk", to_state="Death", transition_type=TransitionType.IMMEDIATE, can_interrupt=False),
            TransitionConfig(from_state="Attack", to_state="Idle", blend_time=0.1),
            TransitionConfig(from_state="Block", to_state="Idle", blend_time=0.1),
        ]
        
        return AnimationBlueprintConfig(
            name=blueprint_name,
            skeleton_path=skeleton_path,
            states=states,
            transitions=transitions,
            enable_blend_spaces=False
        )


def create_standard_character_anim_blueprint(
    unreal_connection,
    name: str,
    skeleton_path: str,
    idle_anim: str,
    walk_anim: str,
    run_anim: Optional[str] = None,
    jump_anim: Optional[str] = None,
    death_anim: Optional[str] = None,
    attack_anim: Optional[str] = None
) -> Dict[str, Any]:
    """
    Convenience function to create a standard character animation blueprint.
    """
    generator = AnimationBlueprintGenerator(unreal_connection)
    config = generator.create_standard_character_animations(
        name=name,
        skeleton_path=skeleton_path,
        idle_anim=idle_anim,
        walk_anim=walk_anim,
        run_anim=run_anim,
        jump_anim=jump_anim,
        death_anim=death_anim,
        attack_anim=attack_anim
    )
    return generator.create_animation_blueprint(config)


def create_combat_anim_blueprint(
    unreal_connection,
    name: str,
    skeleton_path: str,
    idle_anim: str,
    walk_anim: str,
    attack_anim: str,
    block_anim: str,
    hit_anim: str,
    death_anim: str
) -> Dict[str, Any]:
    """
    Convenience function to create a combat animation blueprint.
    """
    generator = AnimationBlueprintGenerator(unreal_connection)
    config = generator.create_combat_animations(
        name=name,
        skeleton_path=skeleton_path,
        idle_anim=idle_anim,
        walk_anim=walk_anim,
        attack_anim=attack_anim,
        block_anim=block_anim,
        hit_anim=hit_anim,
        death_anim=death_anim
    )
    return generator.create_animation_blueprint(config)
