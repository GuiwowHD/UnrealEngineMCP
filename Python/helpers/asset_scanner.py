"""
Asset Scanner System for Unreal Engine MCP

Automatically discovers and catalogs all assets in the project:
- Skeletal Meshes (骨骼网格体)
- Static Meshes (静态网格体)
- Animations (动画)
- Textures (贴图)
- Materials (材质)
- Sound Waves (音效)
- Particle Systems (粒子系统)
- Blueprints (蓝图)

This enables AI to understand what assets are available for game development.
"""

import json
import logging
import re
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path

logger = logging.getLogger("AssetScanner")

class AssetType(Enum):
    SKELETAL_MESH = "SkeletalMesh"
    STATIC_MESH = "StaticMesh"
    ANIMATION = "AnimSequence"
    ANIM_BLUEPRINT = "AnimBlueprint"
    TEXTURE = "Texture2D"
    MATERIAL = "Material"
    MATERIAL_INSTANCE = "MaterialInstanceConstant"
    SOUND = "SoundWave"
    PARTICLE = "ParticleSystem"
    BLUEPRINT = "Blueprint"
    SKELETON = "Skeleton"
    PHYSICS_ASSET = "PhysicsAsset"
    ANIM_MOUNTAGE = "AnimMontage"
    BLEND_SPACE = "BlendSpace"
    ANIM_NOTIFY = "AnimNotify"
    UNKNOWN = "Unknown"

@dataclass
class AssetInfo:
    """Information about a single asset"""
    name: str
    path: str
    asset_type: str
    package_path: str = ""
    
    # For skeletal meshes
    skeleton_path: Optional[str] = None
    physics_asset_path: Optional[str] = None
    bone_count: int = 0
    bone_names: List[str] = field(default_factory=list)
    
    # For animations
    skeleton_ref: Optional[str] = None
    duration: float = 0.0
    frame_count: int = 0
    is_looping: bool = False
    
    # For textures
    width: int = 0
    height: int = 0
    format: str = ""
    
    # For materials
    is_material_instance: bool = False
    parent_material: Optional[str] = None
    
    # For all
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

@dataclass
class AssetCollection:
    """Collection of assets organized by type"""
    skeletal_meshes: List[AssetInfo] = field(default_factory=list)
    static_meshes: List[AssetInfo] = field(default_factory=list)
    animations: List[AssetInfo] = field(default_factory=list)
    anim_blueprints: List[AssetInfo] = field(default_factory=list)
    textures: List[AssetInfo] = field(default_factory=list)
    materials: List[AssetInfo] = field(default_factory=list)
    sounds: List[AssetInfo] = field(default_factory=list)
    particles: List[AssetInfo] = field(default_factory=list)
    blueprints: List[AssetInfo] = field(default_factory=list)
    skeletons: List[AssetInfo] = field(default_factory=list)
    physics_assets: List[AssetInfo] = field(default_factory=list)
    anim_montages: List[AssetInfo] = field(default_factory=list)
    blend_spaces: List[AssetInfo] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "skeletal_meshes": [a.to_dict() for a in self.skeletal_meshes],
            "static_meshes": [a.to_dict() for a in self.static_meshes],
            "animations": [a.to_dict() for a in self.animations],
            "anim_blueprints": [a.to_dict() for a in self.anim_blueprints],
            "textures": [a.to_dict() for a in self.textures],
            "materials": [a.to_dict() for a in self.materials],
            "sounds": [a.to_dict() for a in self.sounds],
            "particles": [a.to_dict() for a in self.particles],
            "blueprints": [a.to_dict() for a in self.blueprints],
            "skeletons": [a.to_dict() for a in self.skeletons],
            "physics_assets": [a.to_dict() for a in self.physics_assets],
            "anim_montages": [a.to_dict() for a in self.anim_montages],
            "blend_spaces": [a.to_dict() for a in self.blend_spaces],
        }
    
    def total_count(self) -> int:
        return (
            len(self.skeletal_meshes) + len(self.static_meshes) +
            len(self.animations) + len(self.anim_blueprints) +
            len(self.textures) + len(self.materials) +
            len(self.sounds) + len(self.particles) +
            len(self.blueprints) + len(self.skeletons) +
            len(self.physics_assets) + len(self.anim_montages) +
            len(self.blend_spaces)
        )

class AssetScanner:
    """
    Scans Unreal Engine project for all available assets.
    
    This class provides comprehensive asset discovery capabilities:
    - Full project scan
    - Category-specific scans
    - Asset relationship mapping
    - Intelligent asset matching
    """
    
    def __init__(self, unreal_connection):
        self.unreal = unreal_connection
        self._cache: Optional[AssetCollection] = None
        self._cache_valid = False
    
    def scan_all(self, force_refresh: bool = False) -> AssetCollection:
        """
        Scan all assets in the project.
        
        Args:
            force_refresh: Force refresh even if cache is valid
        
        Returns:
            AssetCollection with all discovered assets
        """
        if self._cache_valid and not force_refresh and self._cache:
            return self._cache
        
        logger.info("Starting full asset scan...")
        
        self._cache = AssetCollection()
        
        try:
            response = self.unreal.send_command("scan_all_assets", {
                "include_engine_assets": False,
                "include_plugin_assets": False
            })
            
            if response and response.get("status") == "success":
                assets_data = response.get("assets", [])
                
                for asset_data in assets_data:
                    asset_info = self._parse_asset(asset_data)
                    self._add_to_collection(self._cache, asset_info)
                
                self._cache_valid = True
                logger.info(f"Asset scan complete. Found {self._cache.total_count()} assets.")
            else:
                logger.warning("Asset scan returned no results or failed")
                
        except Exception as e:
            logger.error(f"Asset scan error: {e}")
        
        return self._cache
    
    def scan_skeletal_meshes(self) -> List[AssetInfo]:
        """Scan only skeletal meshes with detailed bone information"""
        assets = []
        try:
            response = self.unreal.send_command("scan_assets_by_type", {
                "asset_type": "SkeletalMesh",
                "include_details": True
            })
            
            if response and response.get("status") == "success":
                for data in response.get("assets", []):
                    asset = AssetInfo(
                        name=data.get("name", ""),
                        path=data.get("path", ""),
                        asset_type="SkeletalMesh",
                        skeleton_path=data.get("skeleton"),
                        physics_asset_path=data.get("physics_asset"),
                        bone_count=data.get("bone_count", 0),
                        bone_names=data.get("bone_names", []),
                        metadata=data.get("metadata", {})
                    )
                    assets.append(asset)
        except Exception as e:
            logger.error(f"Error scanning skeletal meshes: {e}")
        
        return assets
    
    def scan_animations(self, skeleton_path: Optional[str] = None) -> List[AssetInfo]:
        """
        Scan animations, optionally filtered by skeleton.
        
        Args:
            skeleton_path: Optional skeleton path to filter animations
        """
        assets = []
        try:
            params = {"asset_type": "AnimSequence", "include_details": True}
            if skeleton_path:
                params["skeleton_filter"] = skeleton_path
            
            response = self.unreal.send_command("scan_assets_by_type", params)
            
            if response and response.get("status") == "success":
                for data in response.get("assets", []):
                    asset = AssetInfo(
                        name=data.get("name", ""),
                        path=data.get("path", ""),
                        asset_type="AnimSequence",
                        skeleton_ref=data.get("skeleton"),
                        duration=data.get("duration", 0.0),
                        frame_count=data.get("frame_count", 0),
                        is_looping=data.get("is_looping", False),
                        metadata=data.get("metadata", {})
                    )
                    assets.append(asset)
        except Exception as e:
            logger.error(f"Error scanning animations: {e}")
        
        return assets
    
    def scan_textures(self) -> List[AssetInfo]:
        """Scan all textures in the project"""
        assets = []
        try:
            response = self.unreal.send_command("scan_assets_by_type", {
                "asset_type": "Texture2D",
                "include_details": True
            })
            
            if response and response.get("status") == "success":
                for data in response.get("assets", []):
                    asset = AssetInfo(
                        name=data.get("name", ""),
                        path=data.get("path", ""),
                        asset_type="Texture2D",
                        width=data.get("width", 0),
                        height=data.get("height", 0),
                        format=data.get("format", ""),
                        metadata=data.get("metadata", {})
                    )
                    assets.append(asset)
        except Exception as e:
            logger.error(f"Error scanning textures: {e}")
        
        return assets
    
    def scan_materials(self) -> List[AssetInfo]:
        """Scan all materials and material instances"""
        assets = []
        try:
            for mat_type in ["Material", "MaterialInstanceConstant"]:
                response = self.unreal.send_command("scan_assets_by_type", {
                    "asset_type": mat_type,
                    "include_details": True
                })
                
                if response and response.get("status") == "success":
                    for data in response.get("assets", []):
                        asset = AssetInfo(
                            name=data.get("name", ""),
                            path=data.get("path", ""),
                            asset_type=mat_type,
                            is_material_instance=(mat_type == "MaterialInstanceConstant"),
                            parent_material=data.get("parent"),
                            metadata=data.get("metadata", {})
                        )
                        assets.append(asset)
        except Exception as e:
            logger.error(f"Error scanning materials: {e}")
        
        return assets
    
    def find_assets_by_pattern(self, pattern: str, asset_type: Optional[str] = None) -> List[AssetInfo]:
        """
        Find assets matching a name pattern.
        
        Args:
            pattern: Regex pattern to match asset names
            asset_type: Optional type filter
        """
        results = []
        collection = self.scan_all()
        
        try:
            regex = re.compile(pattern, re.IGNORECASE)
        except re.error:
            regex = re.compile(re.escape(pattern), re.IGNORECASE)
        
        all_assets = []
        if asset_type:
            type_map = {
                "SkeletalMesh": collection.skeletal_meshes,
                "StaticMesh": collection.static_meshes,
                "AnimSequence": collection.animations,
                "AnimBlueprint": collection.anim_blueprints,
                "Texture2D": collection.textures,
                "Material": collection.materials,
                "SoundWave": collection.sounds,
                "Blueprint": collection.blueprints,
            }
            all_assets = type_map.get(asset_type, [])
        else:
            all_assets = (
                collection.skeletal_meshes + collection.static_meshes +
                collection.animations + collection.anim_blueprints +
                collection.textures + collection.materials +
                collection.sounds + collection.blueprints
            )
        
        for asset in all_assets:
            if regex.search(asset.name):
                results.append(asset)
        
        return results
    
    def get_related_assets(self, asset_path: str) -> Dict[str, List[AssetInfo]]:
        """
        Get all assets related to a specific asset.
        
        For skeletal meshes, this returns:
        - Associated skeleton
        - Physics asset
        - All animations using the same skeleton
        - Materials used
        """
        related = {
            "skeleton": [],
            "physics_asset": [],
            "animations": [],
            "materials": [],
            "textures": []
        }
        
        try:
            response = self.unreal.send_command("get_asset_references", {
                "asset_path": asset_path
            })
            
            if response and response.get("status") == "success":
                refs = response.get("references", {})
                
                collection = self.scan_all()
                
                for ref_path in refs.get("skeletons", []):
                    for skel in collection.skeletons:
                        if skel.path == ref_path:
                            related["skeleton"].append(skel)
                
                for ref_path in refs.get("physics_assets", []):
                    for phys in collection.physics_assets:
                        if phys.path == ref_path:
                            related["physics_asset"].append(phys)
                
                for ref_path in refs.get("animations", []):
                    for anim in collection.animations:
                        if anim.path == ref_path:
                            related["animations"].append(anim)
                
                for ref_path in refs.get("materials", []):
                    for mat in collection.materials:
                        if mat.path == ref_path:
                            related["materials"].append(mat)
                            
        except Exception as e:
            logger.error(f"Error getting related assets: {e}")
        
        return related
    
    def suggest_character_assets(self, character_name: str) -> Dict[str, Any]:
        """
        Intelligently suggest assets for a character based on naming conventions.
        
        This analyzes the project assets and suggests:
        - Skeletal mesh for the character
        - Animations (idle, walk, run, jump, attack, etc.)
        - Materials and textures
        - Physics asset
        """
        suggestions = {
            "skeletal_mesh": None,
            "skeleton": None,
            "physics_asset": None,
            "animations": {
                "idle": [],
                "walk": [],
                "run": [],
                "jump": [],
                "attack": [],
                "death": [],
                "other": []
            },
            "materials": [],
            "textures": []
        }
        
        collection = self.scan_all()
        
        patterns = [
            character_name.lower(),
            character_name.lower().replace(" ", "_"),
            character_name.lower().replace("_", "")
        ]
        
        for mesh in collection.skeletal_meshes:
            mesh_name_lower = mesh.name.lower()
            for pattern in patterns:
                if pattern in mesh_name_lower:
                    suggestions["skeletal_mesh"] = mesh
                    suggestions["skeleton"] = mesh.skeleton_path
                    suggestions["physics_asset"] = mesh.physics_asset_path
                    break
            if suggestions["skeletal_mesh"]:
                break
        
        if suggestions["skeletal_mesh"]:
            skeleton_path = suggestions["skeleton"]
            for anim in collection.animations:
                if skeleton_path and anim.skeleton_ref != skeleton_path:
                    continue
                
                anim_name_lower = anim.name.lower()
                
                if "idle" in anim_name_lower:
                    suggestions["animations"]["idle"].append(anim)
                elif "walk" in anim_name_lower:
                    suggestions["animations"]["walk"].append(anim)
                elif "run" in anim_name_lower:
                    suggestions["animations"]["run"].append(anim)
                elif "jump" in anim_name_lower:
                    suggestions["animations"]["jump"].append(anim)
                elif "attack" in anim_name_lower:
                    suggestions["animations"]["attack"].append(anim)
                elif "death" in anim_name_lower or "die" in anim_name_lower:
                    suggestions["animations"]["death"].append(anim)
                else:
                    suggestions["animations"]["other"].append(anim)
        
        for mat in collection.materials:
            mat_name_lower = mat.name.lower()
            for pattern in patterns:
                if pattern in mat_name_lower:
                    suggestions["materials"].append(mat)
                    break
        
        for tex in collection.textures:
            tex_name_lower = tex.name.lower()
            for pattern in patterns:
                if pattern in tex_name_lower:
                    suggestions["textures"].append(tex)
                    break
        
        return suggestions
    
    def _parse_asset(self, data: Dict[str, Any]) -> AssetInfo:
        """Parse asset data from Unreal response"""
        return AssetInfo(
            name=data.get("name", ""),
            path=data.get("path", ""),
            asset_type=data.get("asset_type", "Unknown"),
            package_path=data.get("package_path", ""),
            skeleton_path=data.get("skeleton"),
            physics_asset_path=data.get("physics_asset"),
            bone_count=data.get("bone_count", 0),
            bone_names=data.get("bone_names", []),
            skeleton_ref=data.get("skeleton_ref"),
            duration=data.get("duration", 0.0),
            frame_count=data.get("frame_count", 0),
            is_looping=data.get("is_looping", False),
            width=data.get("width", 0),
            height=data.get("height", 0),
            format=data.get("format", ""),
            is_material_instance=data.get("is_material_instance", False),
            parent_material=data.get("parent_material"),
            tags=data.get("tags", []),
            metadata=data.get("metadata", {})
        )
    
    def _add_to_collection(self, collection: AssetCollection, asset: AssetInfo):
        """Add an asset to the appropriate collection list"""
        type_map = {
            "SkeletalMesh": collection.skeletal_meshes,
            "StaticMesh": collection.static_meshes,
            "AnimSequence": collection.animations,
            "AnimBlueprint": collection.anim_blueprints,
            "AnimMontage": collection.anim_montages,
            "BlendSpace": collection.blend_spaces,
            "Texture2D": collection.textures,
            "Material": collection.materials,
            "MaterialInstanceConstant": collection.materials,
            "SoundWave": collection.sounds,
            "ParticleSystem": collection.particles,
            "Blueprint": collection.blueprints,
            "Skeleton": collection.skeletons,
            "PhysicsAsset": collection.physics_assets,
        }
        
        target_list = type_map.get(asset.asset_type)
        if target_list is not None:
            target_list.append(asset)
    
    def invalidate_cache(self):
        """Invalidate the asset cache"""
        self._cache_valid = False
        self._cache = None


def create_asset_report(collection: AssetCollection) -> str:
    """Create a human-readable report of all assets"""
    report = []
    report.append("=" * 60)
    report.append("PROJECT ASSET REPORT")
    report.append("=" * 60)
    report.append(f"\nTotal Assets: {collection.total_count()}")
    report.append("")
    
    if collection.skeletal_meshes:
        report.append(f"\n### Skeletal Meshes ({len(collection.skeletal_meshes)})")
        for mesh in collection.skeletal_meshes:
            report.append(f"  - {mesh.name} ({mesh.bone_count} bones)")
    
    if collection.animations:
        report.append(f"\n### Animations ({len(collection.animations)})")
        anim_by_type = {}
        for anim in collection.animations:
            name_lower = anim.name.lower()
            if "idle" in name_lower:
                anim_by_type.setdefault("Idle", []).append(anim)
            elif "walk" in name_lower:
                anim_by_type.setdefault("Walk", []).append(anim)
            elif "run" in name_lower:
                anim_by_type.setdefault("Run", []).append(anim)
            elif "jump" in name_lower:
                anim_by_type.setdefault("Jump", []).append(anim)
            else:
                anim_by_type.setdefault("Other", []).append(anim)
        
        for anim_type, anims in anim_by_type.items():
            report.append(f"  {anim_type}: {len(anims)} animations")
    
    if collection.textures:
        report.append(f"\n### Textures ({len(collection.textures)})")
        for tex in collection.textures[:10]:
            report.append(f"  - {tex.name} ({tex.width}x{tex.height})")
        if len(collection.textures) > 10:
            report.append(f"  ... and {len(collection.textures) - 10} more")
    
    if collection.materials:
        report.append(f"\n### Materials ({len(collection.materials)})")
        for mat in collection.materials[:10]:
            report.append(f"  - {mat.name}")
        if len(collection.materials) > 10:
            report.append(f"  ... and {len(collection.materials) - 10} more")
    
    return "\n".join(report)
