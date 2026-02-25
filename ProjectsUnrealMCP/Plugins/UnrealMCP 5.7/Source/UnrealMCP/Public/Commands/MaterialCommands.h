#pragma once

#include "CoreMinimal.h"
#include "Json.h"

/**
 * Material Commands for Unreal MCP
 * 
 * Provides commands for creating and managing materials:
 * - create_material: Create a new material
 * - create_material_instance: Create a material instance
 * - set_material_texture: Set a texture in a material
 * - set_material_default_value: Set default value for material property
 * - add_material_parameter: Add a parameter to material
 * - set_material_property: Set material property
 * - compile_material: Compile a material
 * - set_character_mesh: Set skeletal mesh on character
 * - set_animation_blueprint: Set animation blueprint on character
 * - apply_material_to_blueprint: Apply material to blueprint component
 */
class UNREALMCP_API FMaterialCommands
{
public:
    FMaterialCommands();
    
    TSharedPtr<FJsonObject> HandleCommand(const FString& CommandType, const TSharedPtr<FJsonObject>& Params);
    
private:
    TArray<FString> RegisteredCommands;
    
    void RegisterCommand(const FString& CommandName);
    
    TSharedPtr<FJsonObject> HandleCreateMaterial(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCreateMaterialInstance(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetMaterialTexture(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetMaterialDefaultValue(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleAddMaterialParameter(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetMaterialProperty(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCompileMaterial(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetCharacterMesh(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetAnimationBlueprint(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleApplyMaterialToBlueprint(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetCharacterMovementProperty(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetComponentProperty(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleAddInputActionNode(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleAddInputAxisNode(const TSharedPtr<FJsonObject>& Params);
};
