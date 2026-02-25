"""
AI Asset Matcher for Unreal Engine MCP

Intelligently matches assets based on:
- Naming conventions
- Asset relationships
- Style consistency
- User requirements
- Semantic analysis

This enables AI to automatically select the right assets for game development.
"""

import json
import logging
import re
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("AssetMatcher")

class AssetCategory(Enum):
    CHARACTER = "Character"
    PROP = "Prop"
    WEAPON = "Weapon"
    VEHICLE = "Vehicle"
    ENVIRONMENT = "Environment"
    EFFECT = "Effect"
    AUDIO = "Audio"
    UI = "UI"
    ANIMATION = "Animation"
    MATERIAL = "Material"

@dataclass
class AssetMatch:
    """Represents a matched asset"""
    asset_path: str
    asset_name: str
    asset_type: str
    confidence: float
    match_reasons: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class CharacterAssetSet:
    """Complete set of assets for a character"""
    skeletal_mesh: Optional[AssetMatch] = None
    skeleton: Optional[AssetMatch] = None
    physics_asset: Optional[AssetMatch] = None
    animations: Dict[str, List[AssetMatch]] = field(default_factory=dict)
    materials: List[AssetMatch] = field(default_factory=list)
    textures: Dict[str, AssetMatch] = field(default_factory=dict)
    
    def is_complete(self) -> bool:
        return self.skeletal_mesh is not None

class AIAssetMatcher:
    """
    AI-powered asset matching system.
    
    This class provides:
    - Intelligent asset discovery
    - Semantic asset matching
    - Relationship analysis
    - Style consistency checking
    - Automatic asset set generation
    """
    
    def __init__(self, asset_scanner):
        self.scanner = asset_scanner
        self._naming_patterns = self._load_naming_patterns()
    
    def _load_naming_patterns(self) -> Dict[str, Dict[str, List[str]]]:
        """Load naming patterns for asset recognition"""
        return {
            "animations": {
                "idle": ["idle", "idling", "stand", "standing"],
                "walk": ["walk", "walking", "wander"],
                "run": ["run", "running", "sprint", "sprinting"],
                "jump": ["jump", "jumping", "leap", "vault"],
                "attack": ["attack", "attacking", "hit", "strike", "slash", "shoot"],
                "death": ["death", "die", "dying", "dead", "kill"],
                "hit": ["hit", "hurt", "damage", "pain", "reaction"],
                "block": ["block", "blocking", "defend", "parry"],
                "crouch": ["crouch", "crouching", "sneak", "stealth"],
                "interact": ["interact", "pickup", "use", "open"],
            },
            "textures": {
                "base_color": ["basecolor", "albedo", "diffuse", "color", "col"],
                "normal": ["normal", "nrm", "norm", "bump"],
                "roughness": ["roughness", "rough", "rgh", "gloss"],
                "metallic": ["metallic", "metal", "mtl"],
                "ao": ["ao", "ambientocclusion", "occlusion", "occ"],
                "emissive": ["emissive", "emission", "glow", "selfillum"],
                "opacity": ["opacity", "alpha", "mask", "transparency"],
            },
            "materials": {
                "skin": ["skin", "flesh", "body"],
                "cloth": ["cloth", "fabric", "clothing", "outfit"],
                "metal": ["metal", "steel", "iron", "gold"],
                "wood": ["wood", "wooden", "timber"],
                "stone": ["stone", "rock", "concrete"],
            }
        }
    
    def find_character_assets(self, character_name: str) -> CharacterAssetSet:
        """
        Find all assets related to a character.
        
        Args:
            character_name: Name of the character to find assets for
        
        Returns:
            CharacterAssetSet with all matched assets
        """
        logger.info(f"Finding assets for character: {character_name}")
        
        asset_set = CharacterAssetSet()
        
        # Get all assets
        collection = self.scanner.scan_all()
        
        # Create search patterns
        patterns = self._create_search_patterns(character_name)
        
        # Find skeletal mesh
        asset_set.skeletal_mesh = self._find_best_match(
            collection.skeletal_meshes, patterns, "skeletal_mesh"
        )
        
        # Find skeleton
        if asset_set.skeletal_mesh:
            skeleton_path = asset_set.skeletal_mesh.metadata.get("skeleton_path")
            if skeleton_path:
                for skel in collection.skeletons:
                    if skel.path == skeleton_path:
                        asset_set.skeleton = AssetMatch(
                            asset_path=skel.path,
                            asset_name=skel.name,
                            asset_type="Skeleton",
                            confidence=1.0,
                            match_reasons=["Referenced by skeletal mesh"]
                        )
                        break
        
        # Find animations
        skeleton_ref = asset_set.skeletal_mesh.metadata.get("skeleton") if asset_set.skeletal_mesh else None
        asset_set.animations = self._find_animations(collection.animations, patterns, skeleton_ref)
        
        # Find materials
        asset_set.materials = self._find_materials(collection.materials, patterns)
        
        # Find textures
        asset_set.textures = self._find_textures(collection.textures, patterns)
        
        return asset_set
    
    def _create_search_patterns(self, name: str) -> List[str]:
        """Create search patterns from a name"""
        patterns = [
            name.lower(),
            name.lower().replace(" ", "_"),
            name.lower().replace("_", ""),
            name.lower().replace("-", "_"),
            name.lower().replace(" ", ""),
        ]
        return list(set(patterns))
    
    def _find_best_match(self, assets: List, patterns: List[str], 
                          asset_type: str) -> Optional[AssetMatch]:
        """Find the best matching asset from a list"""
        best_match = None
        best_confidence = 0.0
        
        for asset in assets:
            asset_name_lower = asset.name.lower()
            
            confidence = 0.0
            reasons = []
            
            for pattern in patterns:
                if asset_name_lower == pattern:
                    confidence = 1.0
                    reasons.append("Exact name match")
                    break
                elif pattern in asset_name_lower:
                    confidence = max(confidence, 0.8)
                    reasons.append(f"Contains '{pattern}'")
            
            if confidence > best_confidence:
                best_confidence = confidence
                best_match = AssetMatch(
                    asset_path=asset.path,
                    asset_name=asset.name,
                    asset_type=asset_type,
                    confidence=confidence,
                    match_reasons=reasons,
                    metadata=asset.to_dict()
                )
        
        return best_match
    
    def _find_animations(self, animations: List, patterns: List[str],
                         skeleton_ref: Optional[str] = None) -> Dict[str, List[AssetMatch]]:
        """Find and categorize animations"""
        categorized = {}
        
        for anim in animations:
            # Filter by skeleton if provided
            if skeleton_ref and anim.skeleton_ref and anim.skeleton_ref != skeleton_ref:
                continue
            
            anim_name_lower = anim.name.lower()
            
            # Check if matches character patterns
            matches_character = False
            for pattern in patterns:
                if pattern in anim_name_lower:
                    matches_character = True
                    break
            
            if not matches_character:
                continue
            
            # Categorize animation
            for anim_type, keywords in self._naming_patterns["animations"].items():
                for keyword in keywords:
                    if keyword in anim_name_lower:
                        match = AssetMatch(
                            asset_path=anim.path,
                            asset_name=anim.name,
                            asset_type="Animation",
                            confidence=0.9,
                            match_reasons=[f"Animation type: {anim_type}"],
                            metadata={"duration": anim.duration, "is_looping": anim.is_looping}
                        )
                        categorized.setdefault(anim_type, []).append(match)
                        break
        
        return categorized
    
    def _find_materials(self, materials: List, patterns: List[str]) -> List[AssetMatch]:
        """Find materials matching patterns"""
        matches = []
        
        for mat in materials:
            mat_name_lower = mat.name.lower()
            
            for pattern in patterns:
                if pattern in mat_name_lower:
                    match = AssetMatch(
                        asset_path=mat.path,
                        asset_name=mat.name,
                        asset_type="Material",
                        confidence=0.8,
                        match_reasons=[f"Contains '{pattern}'"],
                        metadata=mat.to_dict()
                    )
                    matches.append(match)
                    break
        
        return matches
    
    def _find_textures(self, textures: List, patterns: List[str]) -> Dict[str, AssetMatch]:
        """Find and categorize textures"""
        categorized = {}
        
        for tex in textures:
            tex_name_lower = tex.name.lower()
            
            # Check if matches character patterns
            matches_character = False
            for pattern in patterns:
                if pattern in tex_name_lower:
                    matches_character = True
                    break
            
            if not matches_character:
                continue
            
            # Categorize texture
            for tex_type, keywords in self._naming_patterns["textures"].items():
                for keyword in keywords:
                    if keyword in tex_name_lower:
                        match = AssetMatch(
                            asset_path=tex.path,
                            asset_name=tex.name,
                            asset_type="Texture",
                            confidence=0.9,
                            match_reasons=[f"Texture type: {tex_type}"],
                            metadata={"width": tex.width, "height": tex.height}
                        )
                        categorized[tex_type] = match
                        break
        
        return categorized
    
    def suggest_assets_for_description(self, description: str) -> Dict[str, Any]:
        """
        Suggest assets based on a natural language description.
        
        Args:
            description: Natural language description of what's needed
        
        Returns:
            Dictionary with suggested assets
        """
        suggestions = {
            "characters": [],
            "animations": [],
            "materials": [],
            "textures": [],
            "static_meshes": []
        }
        
        description_lower = description.lower()
        
        collection = self.scanner.scan_all()
        
        # Extract keywords from description
        keywords = self._extract_keywords(description)
        
        # Find matching skeletal meshes (characters)
        for mesh in collection.skeletal_meshes:
            mesh_name_lower = mesh.name.lower()
            for keyword in keywords:
                if keyword in mesh_name_lower:
                    suggestions["characters"].append({
                        "path": mesh.path,
                        "name": mesh.name,
                        "confidence": 0.8,
                        "reason": f"Matches keyword '{keyword}'"
                    })
                    break
        
        # Find matching animations
        for anim in collection.animations:
            anim_name_lower = anim.name.lower()
            for keyword in keywords:
                if keyword in anim_name_lower:
                    suggestions["animations"].append({
                        "path": anim.path,
                        "name": anim.name,
                        "confidence": 0.7,
                        "reason": f"Matches keyword '{keyword}'"
                    })
                    break
        
        # Find matching materials
        for mat in collection.materials:
            mat_name_lower = mat.name.lower()
            for keyword in keywords:
                if keyword in mat_name_lower:
                    suggestions["materials"].append({
                        "path": mat.path,
                        "name": mat.name,
                        "confidence": 0.7,
                        "reason": f"Matches keyword '{keyword}'"
                    })
                    break
        
        return suggestions
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract relevant keywords from text"""
        # Common game development terms
        common_terms = [
            "character", "player", "enemy", "npc", "boss",
            "walk", "run", "jump", "attack", "idle", "death",
            "weapon", "sword", "gun", "shield",
            "skin", "cloth", "metal", "wood", "stone",
            "male", "female", "human", "robot", "monster",
            "warrior", "mage", "archer", "knight",
            "fire", "ice", "lightning", "water"
        ]
        
        keywords = []
        text_lower = text.lower()
        
        for term in common_terms:
            if term in text_lower:
                keywords.append(term)
        
        # Extract words that look like names (capitalized)
        words = text.split()
        for word in words:
            if word[0].isupper() and len(word) > 2:
                keywords.append(word.lower())
        
        return list(set(keywords))
    
    def analyze_asset_relationships(self, asset_path: str) -> Dict[str, Any]:
        """
        Analyze relationships between assets.
        
        Returns:
            Dictionary with related assets and their relationships
        """
        return self.scanner.get_related_assets(asset_path)
    
    def validate_asset_set(self, asset_set: CharacterAssetSet) -> Dict[str, Any]:
        """
        Validate that an asset set is complete and consistent.
        
        Returns:
            Validation result with issues and warnings
        """
        result = {
            "valid": True,
            "issues": [],
            "warnings": [],
            "completeness": 0.0
        }
        
        # Check required assets
        if not asset_set.skeletal_mesh:
            result["issues"].append("Missing skeletal mesh")
            result["valid"] = False
        
        # Check animations
        required_animations = ["idle", "walk"]
        for anim_type in required_animations:
            if anim_type not in asset_set.animations or not asset_set.animations[anim_type]:
                result["warnings"].append(f"Missing {anim_type} animation")
        
        # Check materials
        if not asset_set.materials:
            result["warnings"].append("No materials found")
        
        # Calculate completeness
        total_checks = 5
        passed_checks = 0
        
        if asset_set.skeletal_mesh:
            passed_checks += 1
        if asset_set.skeleton:
            passed_checks += 1
        if asset_set.animations:
            passed_checks += 1
        if asset_set.materials:
            passed_checks += 1
        if asset_set.textures:
            passed_checks += 1
        
        result["completeness"] = passed_checks / total_checks
        
        return result


def create_asset_matcher(asset_scanner) -> AIAssetMatcher:
    """Create an AI asset matcher instance"""
    return AIAssetMatcher(asset_scanner)
