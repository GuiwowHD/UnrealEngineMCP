"""
Material Generator System for Unreal Engine MCP

Automatically creates and configures materials with:
- PBR materials (Base Color, Normal, Roughness, Metallic, AO)
- Material instances
- Dynamic material parameters
- Style-based material generation
- Texture-to-material mapping
- Character skin materials
- Environment materials
- VFX materials
"""

import json
import logging
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("MaterialGenerator")

class MaterialType(Enum):
    PBR = "PBR"
    UNLIT = "Unlit"
    SUBSURFACE = "Subsurface"
    FOLIAGE = "Foliage"
    SKIN = "Skin"
    EYE = "Eye"
    HAIR = "Hair"
    CLOTH = "Cloth"
    METAL = "Metal"
    WOOD = "Wood"
    STONE = "Stone"
    WATER = "Water"
    GLASS = "Glass"
    EMISSIVE = "Emissive"
    DECAL = "Decal"
    POST_PROCESS = "PostProcess"

class MaterialStyle(Enum):
    REALISTIC = "Realistic"
    STYLIZED = "Stylized"
    TOON = "Toon"
    LOW_POLY = "LowPoly"
    PIXEL_ART = "PixelArt"
    HAND_PAINTED = "HandPainted"

@dataclass
class TextureSlot:
    """Texture slot configuration"""
    slot_name: str
    texture_path: Optional[str] = None
    default_value: Any = None
    is_sRGB: bool = True
    compression: str = "Default"

@dataclass
class MaterialParameter:
    """Material parameter configuration"""
    name: str
    param_type: str  # Scalar, Vector, Texture
    default_value: Any
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    group: str = "Default"
    description: str = ""

@dataclass
class MaterialConfig:
    """Complete material configuration"""
    name: str
    material_type: MaterialType = MaterialType.PBR
    style: MaterialStyle = MaterialStyle.REALISTIC
    
    # Textures
    base_color_texture: Optional[str] = None
    normal_texture: Optional[str] = None
    roughness_texture: Optional[str] = None
    metallic_texture: Optional[str] = None
    ao_texture: Optional[str] = None
    emissive_texture: Optional[str] = None
    opacity_texture: Optional[str] = None
    
    # Base values (used when no texture)
    base_color: List[float] = field(default_factory=lambda: [0.8, 0.8, 0.8, 1.0])
    roughness: float = 0.5
    metallic: float = 0.0
    ao: float = 1.0
    emissive: List[float] = field(default_factory=lambda: [0.0, 0.0, 0.0, 0.0])
    opacity: float = 1.0
    
    # Advanced settings
    two_sided: bool = False
    translucent: bool = False
    additive: bool = False
    depth_test: bool = True
    
    # Parameters for material instances
    parameters: List[MaterialParameter] = field(default_factory=list)
    
    # Parent material (for instances)
    parent_material: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "material_type": self.material_type.value,
            "style": self.style.value,
            "base_color_texture": self.base_color_texture,
            "normal_texture": self.normal_texture,
            "roughness_texture": self.roughness_texture,
            "metallic_texture": self.metallic_texture,
            "ao_texture": self.ao_texture,
            "emissive_texture": self.emissive_texture,
            "opacity_texture": self.opacity_texture,
            "base_color": self.base_color,
            "roughness": self.roughness,
            "metallic": self.metallic,
            "ao": self.ao,
            "emissive": self.emissive,
            "opacity": self.opacity,
            "two_sided": self.two_sided,
            "translucent": self.translucent,
            "additive": self.additive,
            "depth_test": self.depth_test,
            "parameters": [{"name": p.name, "type": p.param_type, "default": p.default_value, "group": p.group} for p in self.parameters],
            "parent_material": self.parent_material
        }

class MaterialGenerator:
    """
    Generates materials for Unreal Engine.
    
    This class handles:
    - Material creation
    - Texture setup
    - Parameter creation
    - Material instance creation
    - Style-based material generation
    """
    
    def __init__(self, unreal_connection):
        self.unreal = unreal_connection
        self._created_materials: Dict[str, MaterialConfig] = {}
    
    def create_material(self, config: MaterialConfig) -> Dict[str, Any]:
        """
        Create a complete material from configuration.
        
        Args:
            config: Material configuration
        
        Returns:
            Result dictionary with material info
        """
        results = {
            "success": True,
            "material_name": config.name,
            "steps": [],
            "errors": []
        }
        
        try:
            # Step 1: Create base material
            logger.info(f"Creating material: {config.name}")
            step_result = self._create_base_material(config)
            results["steps"].append(("create_material", step_result))
            if not step_result.get("success"):
                results["errors"].append(f"Failed to create material: {step_result.get('error')}")
                results["success"] = False
                return results
            
            # Step 2: Setup textures
            logger.info("Setting up textures...")
            step_result = self._setup_textures(config)
            results["steps"].append(("setup_textures", step_result))
            
            # Step 3: Setup parameters
            if config.parameters:
                logger.info("Setting up parameters...")
                step_result = self._setup_parameters(config)
                results["steps"].append(("setup_parameters", step_result))
            
            # Step 4: Configure material properties
            logger.info("Configuring material properties...")
            step_result = self._configure_properties(config)
            results["steps"].append(("configure_properties", step_result))
            
            # Step 5: Compile material
            logger.info("Compiling material...")
            step_result = self._compile_material(config)
            results["steps"].append(("compile", step_result))
            
            self._created_materials[config.name] = config
            
        except Exception as e:
            logger.error(f"Error creating material: {e}")
            results["success"] = False
            results["errors"].append(str(e))
        
        return results
    
    def _create_base_material(self, config: MaterialConfig) -> Dict[str, Any]:
        """Create the base material asset"""
        response = self.unreal.send_command("create_material", {
            "name": config.name,
            "material_type": config.material_type.value,
            "parent_material": config.parent_material,
            "path": "/Game/Materials"
        })
        return response or {"success": False, "error": "No response"}
    
    def _setup_textures(self, config: MaterialConfig) -> Dict[str, Any]:
        """Setup all texture slots"""
        results = []
        
        texture_slots = [
            ("BaseColor", config.base_color_texture, config.base_color),
            ("Normal", config.normal_texture, None),
            ("Roughness", config.roughness_texture, config.roughness),
            ("Metallic", config.metallic_texture, config.metallic),
            ("AmbientOcclusion", config.ao_texture, config.ao),
            ("Emissive", config.emissive_texture, config.emissive),
            ("Opacity", config.opacity_texture, config.opacity),
        ]
        
        for slot_name, texture_path, default_value in texture_slots:
            if texture_path:
                response = self.unreal.send_command("set_material_texture", {
                    "material_name": config.name,
                    "slot_name": slot_name,
                    "texture_path": texture_path
                })
                results.append((slot_name, response))
            elif default_value is not None:
                response = self.unreal.send_command("set_material_default_value", {
                    "material_name": config.name,
                    "slot_name": slot_name,
                    "value": default_value
                })
                results.append((slot_name, response))
        
        return {"success": True, "textures_set": len(results)}
    
    def _setup_parameters(self, config: MaterialConfig) -> Dict[str, Any]:
        """Setup material parameters"""
        results = []
        
        for param in config.parameters:
            response = self.unreal.send_command("add_material_parameter", {
                "material_name": config.name,
                "parameter_name": param.name,
                "parameter_type": param.param_type,
                "default_value": param.default_value,
                "min_value": param.min_value,
                "max_value": param.max_value,
                "group": param.group,
                "description": param.description
            })
            results.append((param.name, response))
        
        return {"success": True, "parameters_added": len(results)}
    
    def _configure_properties(self, config: MaterialConfig) -> Dict[str, Any]:
        """Configure material properties"""
        properties = {
            "TwoSided": config.two_sided,
            "BlendMode": "BLEND_Translucent" if config.translucent else ("BLEND_Additive" if config.additive else "BLEND_Opaque"),
            "bEnableDepthTest": config.depth_test,
        }
        
        results = []
        for prop_name, prop_value in properties.items():
            response = self.unreal.send_command("set_material_property", {
                "material_name": config.name,
                "property_name": prop_name,
                "property_value": prop_value
            })
            results.append((prop_name, response))
        
        return {"success": True, "properties_set": len(results)}
    
    def _compile_material(self, config: MaterialConfig) -> Dict[str, Any]:
        """Compile the material"""
        response = self.unreal.send_command("compile_material", {
            "material_name": config.name
        })
        return response or {"success": False, "error": "No response"}
    
    def create_material_instance(self, name: str, parent_material: str, 
                                  parameter_overrides: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Create a material instance from a parent material.
        
        Args:
            name: Instance name
            parent_material: Path to parent material
            parameter_overrides: Parameter values to override
        """
        results = {
            "success": True,
            "material_name": name,
            "steps": []
        }
        
        # Create material instance
        response = self.unreal.send_command("create_material_instance", {
            "name": name,
            "parent_material": parent_material,
            "path": "/Game/Materials/Instances"
        })
        results["steps"].append(("create_instance", response))
        
        # Apply parameter overrides
        if parameter_overrides:
            for param_name, param_value in parameter_overrides.items():
                response = self.unreal.send_command("set_material_instance_parameter", {
                    "material_name": name,
                    "parameter_name": param_name,
                    "value": param_value
                })
                results["steps"].append((f"set_{param_name}", response))
        
        return results
    
    def create_character_material(self, character_name: str, 
                                   base_color_texture: str,
                                   normal_texture: str,
                                   style: MaterialStyle = MaterialStyle.REALISTIC,
                                   skin_tone: List[float] = None) -> Dict[str, Any]:
        """
        Create a complete character material set.
        
        Creates:
        - Main body material
        - Skin material (if skin_tone provided)
        - Eye material
        - Hair material
        """
        results = {"success": True, "materials": []}
        
        # Main body material
        body_config = MaterialConfig(
            name=f"{character_name}_Body",
            material_type=MaterialType.PBR,
            style=style,
            base_color_texture=base_color_texture,
            normal_texture=normal_texture,
            parameters=[
                MaterialParameter("Tint", "Vector", [1.0, 1.0, 1.0, 1.0], group="Color"),
                MaterialParameter("RoughnessMultiplier", "Scalar", 1.0, min_value=0.0, max_value=2.0, group="Surface"),
                MaterialParameter("NormalIntensity", "Scalar", 1.0, min_value=0.0, max_value=2.0, group="Surface"),
            ]
        )
        body_result = self.create_material(body_config)
        results["materials"].append(("body", body_result))
        
        # Skin material (if skin tone provided)
        if skin_tone:
            skin_config = MaterialConfig(
                name=f"{character_name}_Skin",
                material_type=MaterialType.SKIN,
                style=style,
                base_color=skin_tone,
                roughness=0.4,
                parameters=[
                    MaterialParameter("SubsurfaceColor", "Vector", [1.0, 0.2, 0.1, 1.0], group="Subsurface"),
                    MaterialParameter("SubsurfaceAmount", "Scalar", 0.5, min_value=0.0, max_value=1.0, group="Subsurface"),
                ]
            )
            skin_result = self.create_material(skin_config)
            results["materials"].append(("skin", skin_result))
        
        # Eye material
        eye_config = MaterialConfig(
            name=f"{character_name}_Eyes",
            material_type=MaterialType.EYE,
            style=style,
            base_color=[1.0, 1.0, 1.0, 1.0],
            roughness=0.1,
            metallic=0.0,
            translucent=True,
            parameters=[
                MaterialParameter("IrisColor", "Vector", [0.3, 0.5, 0.8, 1.0], group="Eye"),
                MaterialParameter("PupilSize", "Scalar", 0.5, min_value=0.1, max_value=1.0, group="Eye"),
            ]
        )
        eye_result = self.create_material(eye_config)
        results["materials"].append(("eyes", eye_result))
        
        return results
    
    def create_environment_material(self, material_name: str,
                                     material_type: MaterialType,
                                     base_color_texture: str = None,
                                     normal_texture: str = None,
                                     roughness: float = 0.5,
                                     metallic: float = 0.0) -> Dict[str, Any]:
        """
        Create an environment material.
        
        Args:
            material_name: Material name
            material_type: Type of environment material
            base_color_texture: Optional base color texture
            normal_texture: Optional normal texture
            roughness: Roughness value
            metallic: Metallic value
        """
        config = MaterialConfig(
            name=material_name,
            material_type=material_type,
            base_color_texture=base_color_texture,
            normal_texture=normal_texture,
            roughness=roughness,
            metallic=metallic,
            parameters=[
                MaterialParameter("Tint", "Vector", [1.0, 1.0, 1.0, 1.0], group="Color"),
                MaterialParameter("RoughnessMultiplier", "Scalar", 1.0, min_value=0.0, max_value=2.0, group="Surface"),
            ]
        )
        
        return self.create_material(config)
    
    def create_water_material(self, name: str, 
                               color: List[float] = None,
                               opacity: float = 0.8) -> Dict[str, Any]:
        """Create a water material"""
        config = MaterialConfig(
            name=name,
            material_type=MaterialType.WATER,
            base_color=color or [0.1, 0.3, 0.5, 1.0],
            roughness=0.0,
            metallic=0.0,
            translucent=True,
            opacity=opacity,
            parameters=[
                MaterialParameter("WaterColor", "Vector", [0.1, 0.3, 0.5, 1.0], group="Water"),
                MaterialParameter("WaveSpeed", "Scalar", 1.0, min_value=0.0, max_value=5.0, group="Water"),
                MaterialParameter("WaveHeight", "Scalar", 10.0, min_value=0.0, max_value=50.0, group="Water"),
                MaterialParameter("FoamAmount", "Scalar", 0.5, min_value=0.0, max_value=1.0, group="Water"),
            ]
        )
        
        return self.create_material(config)
    
    def create_glass_material(self, name: str,
                               tint: List[float] = None,
                               opacity: float = 0.3) -> Dict[str, Any]:
        """Create a glass material"""
        config = MaterialConfig(
            name=name,
            material_type=MaterialType.GLASS,
            base_color=tint or [0.9, 0.9, 0.95, 1.0],
            roughness=0.0,
            metallic=0.0,
            translucent=True,
            opacity=opacity,
            parameters=[
                MaterialParameter("GlassTint", "Vector", [0.9, 0.9, 0.95, 1.0], group="Glass"),
                MaterialParameter("RefractionIndex", "Scalar", 1.52, min_value=1.0, max_value=2.5, group="Glass"),
                MaterialParameter("Roughness", "Scalar", 0.0, min_value=0.0, max_value=1.0, group="Glass"),
            ]
        )
        
        return self.create_material(config)
    
    def auto_match_textures_to_material(self, material_name: str, 
                                         texture_paths: List[str]) -> Dict[str, Any]:
        """
        Automatically match textures to material slots based on naming conventions.
        
        Recognizes patterns like:
        - *_BaseColor, *_Albedo, *_Diffuse -> Base Color
        - *_Normal, *_Nrm -> Normal
        - *_Roughness, *_Rgh -> Roughness
        - *_Metallic, *_Metal -> Metallic
        - *_AO, *_AmbientOcclusion -> AO
        - *_Emissive, *_Emission -> Emissive
        """
        slot_mapping = {
            "basecolor": "BaseColor",
            "albedo": "BaseColor",
            "diffuse": "BaseColor",
            "color": "BaseColor",
            "normal": "Normal",
            "nrm": "Normal",
            "roughness": "Roughness",
            "rgh": "Roughness",
            "rough": "Roughness",
            "metallic": "Metallic",
            "metal": "Metallic",
            "ao": "AmbientOcclusion",
            "ambientocclusion": "AmbientOcclusion",
            "occlusion": "AmbientOcclusion",
            "emissive": "Emissive",
            "emission": "Emissive",
            "glow": "Emissive",
            "opacity": "Opacity",
            "alpha": "Opacity",
            "transparency": "Opacity"
        }
        
        results = {"matched": {}, "unmatched": []}
        
        for texture_path in texture_paths:
            texture_name = texture_path.lower().split("/")[-1].split(".")[0]
            
            matched = False
            for pattern, slot_name in slot_mapping.items():
                if pattern in texture_name:
                    response = self.unreal.send_command("set_material_texture", {
                        "material_name": material_name,
                        "slot_name": slot_name,
                        "texture_path": texture_path
                    })
                    results["matched"][slot_name] = texture_path
                    matched = True
                    break
            
            if not matched:
                results["unmatched"].append(texture_path)
        
        return results


def create_pbr_material(
    unreal_connection,
    name: str,
    base_color_texture: str = None,
    normal_texture: str = None,
    roughness: float = 0.5,
    metallic: float = 0.0,
    **kwargs
) -> Dict[str, Any]:
    """Convenience function to create a PBR material"""
    config = MaterialConfig(
        name=name,
        material_type=MaterialType.PBR,
        base_color_texture=base_color_texture,
        normal_texture=normal_texture,
        roughness=roughness,
        metallic=metallic,
        **kwargs
    )
    
    generator = MaterialGenerator(unreal_connection)
    return generator.create_material(config)


def create_character_material_set(
    unreal_connection,
    character_name: str,
    base_color_texture: str,
    normal_texture: str,
    style: str = "Realistic",
    skin_tone: List[float] = None
) -> Dict[str, Any]:
    """Convenience function to create a complete character material set"""
    generator = MaterialGenerator(unreal_connection)
    return generator.create_character_material(
        character_name=character_name,
        base_color_texture=base_color_texture,
        normal_texture=normal_texture,
        style=MaterialStyle(style),
        skin_tone=skin_tone
    )
