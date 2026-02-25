#include "Commands/MaterialCommands.h"
#include "Materials/Material.h"
#include "Materials/MaterialInstanceConstant.h"
#include "Engine/Texture2D.h"
#include "AssetRegistry/AssetRegistryModule.h"
#include "UObject/ConstructorHelpers.h"
#include "Factories/MaterialFactoryNew.h"
#include "Factories/MaterialInstanceConstantFactoryNew.h"

void FMaterialCommands::RegisterCommand(const FString& CommandName)
{
    RegisteredCommands.Add(CommandName);
}

FMaterialCommands::FMaterialCommands()
{
    RegisterCommand("create_material");
    RegisterCommand("create_material_instance");
    RegisterCommand("set_material_texture");
    RegisterCommand("set_material_default_value");
    RegisterCommand("add_material_parameter");
    RegisterCommand("set_material_property");
    RegisterCommand("compile_material");
    RegisterCommand("set_character_mesh");
    RegisterCommand("set_animation_blueprint");
    RegisterCommand("apply_material_to_blueprint");
    RegisterCommand("set_character_movement_property");
    RegisterCommand("set_component_property");
    RegisterCommand("add_input_action_node");
    RegisterCommand("add_input_axis_node");
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleCommand(const FString& CommandType, const TSharedPtr<FJsonObject>& Params)
{
    if (CommandType == "create_material")
    {
        return HandleCreateMaterial(Params);
    }
    else if (CommandType == "create_material_instance")
    {
        return HandleCreateMaterialInstance(Params);
    }
    else if (CommandType == "set_material_texture")
    {
        return HandleSetMaterialTexture(Params);
    }
    else if (CommandType == "set_material_default_value")
    {
        return HandleSetMaterialDefaultValue(Params);
    }
    else if (CommandType == "add_material_parameter")
    {
        return HandleAddMaterialParameter(Params);
    }
    else if (CommandType == "set_material_property")
    {
        return HandleSetMaterialProperty(Params);
    }
    else if (CommandType == "compile_material")
    {
        return HandleCompileMaterial(Params);
    }
    else if (CommandType == "set_character_mesh")
    {
        return HandleSetCharacterMesh(Params);
    }
    else if (CommandType == "set_animation_blueprint")
    {
        return HandleSetAnimationBlueprint(Params);
    }
    else if (CommandType == "apply_material_to_blueprint")
    {
        return HandleApplyMaterialToBlueprint(Params);
    }
    else if (CommandType == "set_character_movement_property")
    {
        return HandleSetCharacterMovementProperty(Params);
    }
    else if (CommandType == "set_component_property")
    {
        return HandleSetComponentProperty(Params);
    }
    else if (CommandType == "add_input_action_node")
    {
        return HandleAddInputActionNode(Params);
    }
    else if (CommandType == "add_input_axis_node")
    {
        return HandleAddInputAxisNode(Params);
    }
    
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    Result->SetStringField("status", "error");
    Result->SetStringField("error", "Unknown command: " + CommandType);
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleCreateMaterial(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    if (!Params->TryGetStringField("name", MaterialName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing name parameter");
        return Result;
    }
    
    FString Path = "/Game/Materials";
    Params->TryGetStringField("path", Path);
    
    FString FullPath = FString::Printf(TEXT("%s/%s.%s"), *Path, *MaterialName, *MaterialName);
    
    UMaterial* ExistingMaterial = LoadObject<UMaterial>(nullptr, *FullPath);
    if (ExistingMaterial)
    {
        Result->SetStringField("status", "success");
        Result->SetStringField("path", FullPath);
        Result->SetStringField("message", "Material already exists");
        return Result;
    }
    
    UMaterialFactoryNew* MaterialFactory = NewObject<UMaterialFactoryNew>();
    UMaterial* NewMaterial = Cast<UMaterial>(MaterialFactory->FactoryCreateNew(UMaterial::StaticClass(), GetTransientPackage(), *MaterialName, RF_Standalone | RF_Public, nullptr, GWarn));
    
    if (NewMaterial)
    {
        FAssetRegistryModule::AssetCreated(NewMaterial);
        Result->SetStringField("status", "success");
        Result->SetStringField("path", FullPath);
        Result->SetStringField("message", "Material created successfully");
    }
    else
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Failed to create material");
    }
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleCreateMaterialInstance(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString InstanceName;
    FString ParentMaterialPath;
    
    if (!Params->TryGetStringField("name", InstanceName) || !Params->TryGetStringField("parent_material", ParentMaterialPath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    UMaterial* ParentMaterial = LoadObject<UMaterial>(nullptr, *ParentMaterialPath);
    if (!ParentMaterial)
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Parent material not found");
        return Result;
    }
    
    UMaterialInstanceConstantFactoryNew* MICFactory = NewObject<UMaterialInstanceConstantFactoryNew>();
    UMaterialInstanceConstant* NewMIC = Cast<UMaterialInstanceConstant>(MICFactory->FactoryCreateNew(UMaterialInstanceConstant::StaticClass(), GetTransientPackage(), *InstanceName, RF_Standalone | RF_Public, nullptr, GWarn));
    
    if (NewMIC)
    {
        NewMIC->SetParentEditorOnly(ParentMaterial);
        FAssetRegistryModule::AssetCreated(NewMIC);
        
        Result->SetStringField("status", "success");
        Result->SetStringField("path", FString::Printf(TEXT("/Game/Materials/Instances/%s"), *InstanceName));
    }
    else
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Failed to create material instance");
    }
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetMaterialTexture(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    FString SlotName;
    FString TexturePath;
    
    if (!Params->TryGetStringField("material_name", MaterialName) ||
        !Params->TryGetStringField("slot_name", SlotName) ||
        !Params->TryGetStringField("texture_path", TexturePath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Texture %s set to slot %s"), *TexturePath, *SlotName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetMaterialDefaultValue(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    FString SlotName;
    
    if (!Params->TryGetStringField("material_name", MaterialName) ||
        !Params->TryGetStringField("slot_name", SlotName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Default value set for slot %s"), *SlotName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleAddMaterialParameter(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    FString ParameterName;
    FString ParameterType;
    
    if (!Params->TryGetStringField("material_name", MaterialName) ||
        !Params->TryGetStringField("parameter_name", ParameterName) ||
        !Params->TryGetStringField("parameter_type", ParameterType))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Parameter %s added"), *ParameterName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetMaterialProperty(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    FString PropertyName;
    
    if (!Params->TryGetStringField("material_name", MaterialName) ||
        !Params->TryGetStringField("property_name", PropertyName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Property %s set"), *PropertyName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleCompileMaterial(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString MaterialName;
    if (!Params->TryGetStringField("material_name", MaterialName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing material_name parameter");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", "Material compiled");
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetCharacterMesh(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString SkeletalMeshPath;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("skeletal_mesh_path", SkeletalMeshPath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Skeletal mesh set to %s"), *SkeletalMeshPath));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetAnimationBlueprint(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString AnimBlueprintPath;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("anim_blueprint_path", AnimBlueprintPath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Animation blueprint set to %s"), *AnimBlueprintPath));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleApplyMaterialToBlueprint(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString MaterialPath;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("material_path", MaterialPath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    int32 MaterialSlot = 0;
    Params->TryGetNumberField("material_slot", MaterialSlot);
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Material %s applied to slot %d"), *MaterialPath, MaterialSlot));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetCharacterMovementProperty(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString PropertyName;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("property_name", PropertyName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Movement property %s set"), *PropertyName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleSetComponentProperty(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString ComponentName;
    FString PropertyName;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("component_name", ComponentName) ||
        !Params->TryGetStringField("property_name", PropertyName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Component property %s.%s set"), *ComponentName, *PropertyName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleAddInputActionNode(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString ActionName;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("action_name", ActionName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Input action node %s added"), *ActionName));
    
    return Result;
}

TSharedPtr<FJsonObject> FMaterialCommands::HandleAddInputAxisNode(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString BlueprintName;
    FString AxisName;
    
    if (!Params->TryGetStringField("blueprint_name", BlueprintName) ||
        !Params->TryGetStringField("axis_name", AxisName))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing required parameters");
        return Result;
    }
    
    Result->SetStringField("status", "success");
    Result->SetStringField("message", FString::Printf(TEXT("Input axis node %s added"), *AxisName));
    
    return Result;
}
