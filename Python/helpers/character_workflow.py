"""
One-Click Character Generation Workflow for Unreal Engine MCP

This module provides a complete automated workflow for creating game characters:

1. Scan project assets (models, animations, textures)
2. Match assets to character requirements
3. Create character blueprint with all components
4. Generate animation blueprint with state machine
5. Create and apply materials
6. Configure gameplay systems
7. Test and validate

Just tell the AI what kind of character you want, and it handles everything!
"""

import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from enum import Enum
import time

logger = logging.getLogger("CharacterWorkflow")

class CharacterArchetype(Enum):
    PLAYER = "Player"
    WARRIOR = "Warrior"
    MAGE = "Mage"
    ARCHER = "Archer"
    ROGUE = "Rogue"
    TANK = "Tank"
    HEALER = "Healer"
    NPC_VILLAGER = "NPC_Villager"
    NPC_MERCHANT = "NPC_Merchant"
    ENEMY_MELEE = "Enemy_Melee"
    ENEMY_RANGED = "Enemy_Ranged"
    BOSS = "Boss"
    COMPANION = "Companion"
    MOUNT = "Mount"
    CUSTOM = "Custom"

@dataclass
class CharacterRequirements:
    """User requirements for character generation"""
    name: str
    archetype: CharacterArchetype = CharacterArchetype.PLAYER
    
    # Asset references (optional - will auto-detect if not provided)
    skeletal_mesh_path: Optional[str] = None
    skeleton_path: Optional[str] = None
    
    # Animation references (optional)
    idle_animation: Optional[str] = None
    walk_animation: Optional[str] = None
    run_animation: Optional[str] = None
    jump_animation: Optional[str] = None
    attack_animation: Optional[str] = None
    death_animation: Optional[str] = None
    
    # Material references (optional)
    base_color_texture: Optional[str] = None
    normal_texture: Optional[str] = None
    
    # Stats
    max_health: float = 100.0
    max_stamina: float = 100.0
    walk_speed: float = 600.0
    run_speed: float = 900.0
    jump_height: float = 420.0
    attack_damage: float = 10.0
    
    # Features
    enable_combat: bool = True
    enable_stamina: bool = True
    enable_inventory: bool = False
    enable_interaction: bool = True
    
    # Style
    art_style: str = "Realistic"  # Realistic, Stylized, Toon, LowPoly
    
    # Additional options
    create_ai_controller: bool = False
    create_materials: bool = True
    auto_assign_animations: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "archetype": self.archetype.value,
            "skeletal_mesh_path": self.skeletal_mesh_path,
            "skeleton_path": self.skeleton_path,
            "idle_animation": self.idle_animation,
            "walk_animation": self.walk_animation,
            "run_animation": self.run_animation,
            "jump_animation": self.jump_animation,
            "attack_animation": self.attack_animation,
            "death_animation": self.death_animation,
            "base_color_texture": self.base_color_texture,
            "normal_texture": self.normal_texture,
            "max_health": self.max_health,
            "max_stamina": self.max_stamina,
            "walk_speed": self.walk_speed,
            "run_speed": self.run_speed,
            "jump_height": self.jump_height,
            "attack_damage": self.attack_damage,
            "enable_combat": self.enable_combat,
            "enable_stamina": self.enable_stamina,
            "enable_inventory": self.enable_inventory,
            "enable_interaction": self.enable_interaction,
            "art_style": self.art_style,
            "create_ai_controller": self.create_ai_controller,
            "create_materials": self.create_materials,
            "auto_assign_animations": self.auto_assign_animations
        }

@dataclass
class GenerationResult:
    """Result of character generation"""
    success: bool
    character_name: str
    blueprint_path: Optional[str] = None
    animation_blueprint_path: Optional[str] = None
    materials: List[str] = field(default_factory=list)
    steps_completed: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    time_taken: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "success": self.success,
            "character_name": self.character_name,
            "blueprint_path": self.blueprint_path,
            "animation_blueprint_path": self.animation_blueprint_path,
            "materials": self.materials,
            "steps_completed": self.steps_completed,
            "errors": self.errors,
            "warnings": self.warnings,
            "time_taken": self.time_taken
        }

class CharacterGenerationWorkflow:
    """
    Complete automated character generation workflow.
    
    This class orchestrates the entire character creation process:
    1. Asset scanning and matching
    2. Character blueprint creation
    3. Animation blueprint creation
    4. Material creation and assignment
    5. Component setup
    6. Validation
    """
    
    def __init__(self, unreal_connection):
        self.unreal = unreal_connection
        
        # Import helper modules
        from .asset_scanner import AssetScanner
        from .asset_matcher import AIAssetMatcher
        from .character_generator import CharacterBlueprintGenerator, CharacterConfig, CharacterType
        from .animation_generator import AnimationBlueprintGenerator, AnimationBlueprintConfig
        from .material_generator import MaterialGenerator, MaterialConfig, MaterialStyle
        
        self.scanner = AssetScanner(unreal_connection)
        self.matcher = AIAssetMatcher(self.scanner)
        self.character_gen = CharacterBlueprintGenerator(unreal_connection)
        self.anim_gen = AnimationBlueprintGenerator(unreal_connection)
        self.material_gen = MaterialGenerator(unreal_connection)
    
    def generate_character(self, requirements: CharacterRequirements) -> GenerationResult:
        """
        Generate a complete character from requirements.
        
        Args:
            requirements: Character requirements specification
        
        Returns:
            GenerationResult with all created assets
        """
        start_time = time.time()
        
        result = GenerationResult(
            success=False,
            character_name=requirements.name
        )
        
        try:
            # Step 1: Scan and match assets
            logger.info(f"[1/6] Scanning assets for {requirements.name}...")
            result.steps_completed.append("scan_assets")
            asset_set = self._scan_and_match_assets(requirements)
            
            if not asset_set.skeletal_mesh:
                result.errors.append("No skeletal mesh found for character")
                result.warnings.append("Please provide a skeletal mesh or ensure assets follow naming conventions")
                result.time_taken = time.time() - start_time
                return result
            
            # Update requirements with found assets
            requirements.skeletal_mesh_path = asset_set.skeletal_mesh.asset_path
            
            # Step 2: Create character blueprint
            logger.info(f"[2/6] Creating character blueprint...")
            char_result = self._create_character_blueprint(requirements, asset_set)
            if char_result.get("success"):
                result.steps_completed.append("create_blueprint")
                result.blueprint_path = f"/Game/Blueprints/Characters/{requirements.name}"
            else:
                result.errors.append(f"Failed to create blueprint: {char_result.get('error')}")
            
            # Step 3: Create animation blueprint
            logger.info(f"[3/6] Creating animation blueprint...")
            anim_result = self._create_animation_blueprint(requirements, asset_set)
            if anim_result.get("success"):
                result.steps_completed.append("create_animation_blueprint")
                result.animation_blueprint_path = f"/Game/Blueprints/Animations/{requirements.name}_AnimBP"
            else:
                result.warnings.append(f"Animation blueprint creation: {anim_result.get('error', 'Unknown error')}")
            
            # Step 4: Create materials
            if requirements.create_materials:
                logger.info(f"[4/6] Creating materials...")
                mat_result = self._create_materials(requirements, asset_set)
                if mat_result.get("success"):
                    result.steps_completed.append("create_materials")
                    result.materials = mat_result.get("created_materials", [])
                else:
                    result.warnings.append("Material creation had issues")
            
            # Step 5: Setup components and references
            logger.info(f"[5/6] Setting up components...")
            setup_result = self._setup_components(requirements, result)
            if setup_result.get("success"):
                result.steps_completed.append("setup_components")
            
            # Step 6: Final compilation and validation
            logger.info(f"[6/6] Finalizing...")
            final_result = self._finalize(requirements)
            if final_result.get("success"):
                result.steps_completed.append("finalize")
            
            result.success = True
            
        except Exception as e:
            logger.error(f"Character generation failed: {e}")
            result.errors.append(str(e))
            result.success = False
        
        result.time_taken = time.time() - start_time
        return result
    
    def _scan_and_match_assets(self, requirements: CharacterRequirements):
        """Scan project and match assets to requirements"""
        return self.matcher.find_character_assets(requirements.name)
    
    def _create_character_blueprint(self, requirements: CharacterRequirements, 
                                     asset_set) -> Dict[str, Any]:
        """Create the character blueprint"""
        from .character_generator import CharacterConfig, CharacterType
        
        # Determine character type
        type_map = {
            CharacterArchetype.PLAYER: CharacterType.PLAYER,
            CharacterArchetype.WARRIOR: CharacterType.PLAYER,
            CharacterArchetype.MAGE: CharacterType.PLAYER,
            CharacterArchetype.ARCHER: CharacterType.PLAYER,
            CharacterArchetype.ROGUE: CharacterType.PLAYER,
            CharacterArchetype.TANK: CharacterType.PLAYER,
            CharacterArchetype.HEALER: CharacterType.PLAYER,
            CharacterArchetype.NPC_VILLAGER: CharacterType.NPC,
            CharacterArchetype.NPC_MERCHANT: CharacterType.NPC,
            CharacterArchetype.ENEMY_MELEE: CharacterType.ENEMY,
            CharacterArchetype.ENEMY_RANGED: CharacterType.ENEMY,
            CharacterArchetype.BOSS: CharacterType.BOSS,
            CharacterArchetype.COMPANION: CharacterType.COMPANION,
            CharacterArchetype.MOUNT: CharacterType.MOUNT,
        }
        
        char_type = type_map.get(requirements.archetype, CharacterType.PLAYER)
        
        config = CharacterConfig(
            name=requirements.name,
            character_type=char_type,
            skeletal_mesh_path=requirements.skeletal_mesh_path,
            animation_blueprint_path=f"/Game/Blueprints/Animations/{requirements.name}_AnimBP",
            walk_speed=requirements.walk_speed,
            run_speed=requirements.run_speed,
            jump_height=requirements.jump_height,
            max_health=requirements.max_health,
            max_stamina=requirements.max_stamina,
            enable_combat=requirements.enable_combat,
            enable_stamina_system=requirements.enable_stamina,
            enable_inventory=requirements.enable_inventory,
            enable_interaction=requirements.enable_interaction,
        )
        
        if char_type in [CharacterType.ENEMY, CharacterType.BOSS, CharacterType.NPC]:
            return self.character_gen.create_ai_character(config)
        return self.character_gen.create_character(config)
    
    def _create_animation_blueprint(self, requirements: CharacterRequirements,
                                     asset_set) -> Dict[str, Any]:
        """Create the animation blueprint"""
        # Get skeleton path
        skeleton_path = requirements.skeleton_path
        if not skeleton_path and asset_set.skeleton:
            skeleton_path = asset_set.skeleton.asset_path
        if not skeleton_path and asset_set.skeletal_mesh:
            skeleton_path = asset_set.skeletal_mesh.metadata.get("skeleton_path")
        
        if not skeleton_path:
            return {"success": False, "error": "No skeleton found"}
        
        # Get animation paths
        idle_anim = requirements.idle_animation
        walk_anim = requirements.walk_animation
        run_anim = requirements.run_animation
        jump_anim = requirements.jump_animation
        attack_anim = requirements.attack_animation
        death_anim = requirements.death_animation
        
        # Auto-assign animations if enabled
        if requirements.auto_assign_animations:
            if not idle_anim and "idle" in asset_set.animations and asset_set.animations["idle"]:
                idle_anim = asset_set.animations["idle"][0].asset_path
            if not walk_anim and "walk" in asset_set.animations and asset_set.animations["walk"]:
                walk_anim = asset_set.animations["walk"][0].asset_path
            if not run_anim and "run" in asset_set.animations and asset_set.animations["run"]:
                run_anim = asset_set.animations["run"][0].asset_path
            if not jump_anim and "jump" in asset_set.animations and asset_set.animations["jump"]:
                jump_anim = asset_set.animations["jump"][0].asset_path
            if not attack_anim and "attack" in asset_set.animations and asset_set.animations["attack"]:
                attack_anim = asset_set.animations["attack"][0].asset_path
            if not death_anim and "death" in asset_set.animations and asset_set.animations["death"]:
                death_anim = asset_set.animations["death"][0].asset_path
        
        # Create animation config
        anim_config = self.anim_gen.create_standard_character_animations(
            blueprint_name=f"{requirements.name}_AnimBP",
            skeleton_path=skeleton_path,
            idle_anim=idle_anim,
            walk_anim=walk_anim,
            run_anim=run_anim,
            jump_anim=jump_anim,
            death_anim=death_anim,
            attack_anim=attack_anim
        )
        
        return self.anim_gen.create_animation_blueprint(anim_config)
    
    def _create_materials(self, requirements: CharacterRequirements,
                          asset_set) -> Dict[str, Any]:
        """Create materials for the character"""
        result = {"success": True, "created_materials": []}
        
        # Get textures
        base_color = requirements.base_color_texture
        normal = requirements.normal_texture
        
        if asset_set.textures:
            if not base_color and "base_color" in asset_set.textures:
                base_color = asset_set.textures["base_color"].asset_path
            if not normal and "normal" in asset_set.textures:
                normal = asset_set.textures["normal"].asset_path
        
        # Create main material
        mat_result = self.material_gen.create_character_material(
            character_name=requirements.name,
            base_color_texture=base_color,
            normal_texture=normal,
            style=requirements.art_style
        )
        
        if mat_result.get("success"):
            result["created_materials"].extend(
                [m[0] for m in mat_result.get("materials", [])]
            )
        
        return result
    
    def _setup_components(self, requirements: CharacterRequirements,
                          result: GenerationResult) -> Dict[str, Any]:
        """Setup additional components"""
        # Apply materials to skeletal mesh
        if result.materials:
            for mat_path in result.materials:
                self.unreal.send_command("apply_material_to_blueprint", {
                    "blueprint_name": requirements.name,
                    "material_path": mat_path,
                    "material_slot": 0
                })
        
        return {"success": True}
    
    def _finalize(self, requirements: CharacterRequirements) -> Dict[str, Any]:
        """Final compilation and validation"""
        # Compile blueprint
        response = self.unreal.send_command("compile_blueprint", {
            "blueprint_name": requirements.name
        })
        
        return response or {"success": False}
    
    def generate_from_description(self, description: str) -> GenerationResult:
        """
        Generate a character from a natural language description.
        
        Args:
            description: Natural language description of the character
        
        Returns:
            GenerationResult
        """
        # Parse description
        requirements = self._parse_description(description)
        return self.generate_character(requirements)
    
    def _parse_description(self, description: str) -> CharacterRequirements:
        """Parse natural language description into requirements"""
        description_lower = description.lower()
        
        # Extract name
        name = "GeneratedCharacter"
        words = description.split()
        for word in words:
            if word[0].isupper() and len(word) > 2:
                name = word
                break
        
        # Determine archetype
        archetype = CharacterArchetype.PLAYER
        if "enemy" in description_lower:
            archetype = CharacterArchetype.ENEMY_MELEE
        elif "boss" in description_lower:
            archetype = CharacterArchetype.BOSS
        elif "npc" in description_lower or "villager" in description_lower:
            archetype = CharacterArchetype.NPC_VILLAGER
        elif "warrior" in description_lower or "fighter" in description_lower:
            archetype = CharacterArchetype.WARRIOR
        elif "mage" in description_lower or "wizard" in description_lower:
            archetype = CharacterArchetype.MAGE
        elif "archer" in description_lower or "ranger" in description_lower:
            archetype = CharacterArchetype.ARCHER
        
        # Determine style
        style = "Realistic"
        if "toon" in description_lower or "cartoon" in description_lower:
            style = "Toon"
        elif "stylized" in description_lower:
            style = "Stylized"
        elif "low poly" in description_lower or "lowpoly" in description_lower:
            style = "LowPoly"
        
        # Determine features
        enable_combat = "combat" in description_lower or "attack" in description_lower or "fight" in description_lower
        enable_stamina = "stamina" in description_lower or "energy" in description_lower
        
        return CharacterRequirements(
            name=name,
            archetype=archetype,
            art_style=style,
            enable_combat=enable_combat,
            enable_stamina=enable_stamina
        )


def create_character_from_description(unreal_connection, description: str) -> Dict[str, Any]:
    """
    One-line function to create a character from description.
    
    Usage:
        result = create_character_from_description(unreal, "Create a warrior character named Thorin")
    """
    workflow = CharacterGenerationWorkflow(unreal_connection)
    result = workflow.generate_from_description(description)
    return result.to_dict()


def create_character_with_assets(unreal_connection, name: str,
                                  skeletal_mesh_path: str,
                                  idle_animation: str = None,
                                  walk_animation: str = None,
                                  **kwargs) -> Dict[str, Any]:
    """
    Create a character with specified assets.
    
    Usage:
        result = create_character_with_assets(
            unreal,
            name="Hero",
            skeletal_mesh_path="/Game/Characters/Hero/SK_Hero",
            idle_animation="/Game/Characters/Hero/Animations/Idle",
            walk_animation="/Game/Characters/Hero/Animations/Walk"
        )
    """
    requirements = CharacterRequirements(
        name=name,
        skeletal_mesh_path=skeletal_mesh_path,
        idle_animation=idle_animation,
        walk_animation=walk_animation,
        **kwargs
    )
    
    workflow = CharacterGenerationWorkflow(unreal_connection)
    result = workflow.generate_character(requirements)
    return result.to_dict()
