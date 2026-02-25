#include "Commands/AssetScannerCommands.h"
#include "AssetRegistry/AssetRegistryModule.h"
#include "AssetRegistry/AssetData.h"
#include "Engine/AssetManager.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/StaticMesh.h"
#include "Animation/AnimSequence.h"
#include "Materials/Material.h"
#include "Materials/MaterialInstanceConstant.h"
#include "Engine/Texture2D.h"
#include "Sound/SoundWave.h"
#include "Particles/ParticleSystem.h"
#include "Engine/Blueprint.h"
#include "Animation/Skeleton.h"
#include "PhysicsEngine/PhysicsAsset.h"

void FAssetScannerCommands::RegisterCommand(const FString& CommandName)
{
    RegisteredCommands.Add(CommandName);
}

FAssetScannerCommands::FAssetScannerCommands()
{
    RegisterCommand("scan_all_assets");
    RegisterCommand("scan_assets_by_type");
    RegisterCommand("get_asset_references");
    RegisterCommand("find_assets_by_pattern");
}

TSharedPtr<FJsonObject> FAssetScannerCommands::HandleCommand(const FString& CommandType, const TSharedPtr<FJsonObject>& Params)
{
    if (CommandType == "scan_all_assets")
    {
        return HandleScanAllAssets(Params);
    }
    else if (CommandType == "scan_assets_by_type")
    {
        return HandleScanAssetsByType(Params);
    }
    else if (CommandType == "get_asset_references")
    {
        return HandleGetAssetReferences(Params);
    }
    else if (CommandType == "find_assets_by_pattern")
    {
        return HandleFindAssetsByPattern(Params);
    }
    
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    Result->SetStringField("status", "error");
    Result->SetStringField("error", "Unknown command: " + CommandType);
    return Result;
}

TSharedPtr<FJsonObject> FAssetScannerCommands::HandleScanAllAssets(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    bool bIncludeEngine = false;
    bool bIncludePlugins = false;
    Params->TryGetBoolField("include_engine_assets", bIncludeEngine);
    Params->TryGetBoolField("include_plugin_assets", bIncludePlugins);
    
    FAssetRegistryModule& AssetRegistryModule = FModuleManager::LoadModuleChecked<FAssetRegistryModule>("AssetRegistry");
    IAssetRegistry& AssetRegistry = AssetRegistryModule.Get();
    
    TArray<FAssetData> AllAssets;
    AssetRegistry.GetAllAssets(AllAssets, true);
    
    TArray<TSharedPtr<FJsonValue>> AssetsArray;
    
    for (const FAssetData& AssetData : AllAssets)
    {
        FString PackagePath = AssetData.PackagePath.ToString();
        
        if (!bIncludeEngine && PackagePath.StartsWith("/Engine/"))
        {
            continue;
        }
        
        if (!bIncludePlugins && PackagePath.StartsWith("/") && PackagePath.Contains("/Plugins/"))
        {
            continue;
        }
        
        UClass* AssetClass = AssetData.GetClass();
        if (!AssetClass)
        {
            continue;
        }
        
        FString TypeName = GetAssetTypeName(AssetClass);
        if (TypeName.IsEmpty())
        {
            continue;
        }
        
        TSharedPtr<FJsonObject> AssetInfo = MakeShareable(new FJsonObject);
        AssetInfo->SetStringField("name", AssetData.AssetName.ToString());
        AssetInfo->SetStringField("path", AssetData.ObjectPath.ToString());
        AssetInfo->SetStringField("package_path", PackagePath);
        AssetInfo->SetStringField("asset_type", TypeName);
        
        AssetsArray.Add(MakeShareable(new FJsonValueObject(AssetInfo)));
    }
    
    Result->SetStringField("status", "success");
    Result->SetNumberField("total_count", AssetsArray.Num());
    Result->SetArrayField("assets", AssetsArray);
    
    return Result;
}

TSharedPtr<FJsonObject> FAssetScannerCommands::HandleScanAssetsByType(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString AssetType;
    if (!Params->TryGetStringField("asset_type", AssetType))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing asset_type parameter");
        return Result;
    }
    
    bool bIncludeDetails = false;
    Params->TryGetBoolField("include_details", bIncludeDetails);
    
    FAssetRegistryModule& AssetRegistryModule = FModuleManager::LoadModuleChecked<FAssetRegistryModule>("AssetRegistry");
    IAssetRegistry& AssetRegistry = AssetRegistryModule.Get();
    
    UClass* FilterClass = nullptr;
    
    if (AssetType == "SkeletalMesh")
    {
        FilterClass = USkeletalMesh::StaticClass();
    }
    else if (AssetType == "StaticMesh")
    {
        FilterClass = UStaticMesh::StaticClass();
    }
    else if (AssetType == "AnimSequence")
    {
        FilterClass = UAnimSequence::StaticClass();
    }
    else if (AssetType == "Texture2D")
    {
        FilterClass = UTexture2D::StaticClass();
    }
    else if (AssetType == "Material")
    {
        FilterClass = UMaterial::StaticClass();
    }
    else if (AssetType == "MaterialInstanceConstant")
    {
        FilterClass = UMaterialInstanceConstant::StaticClass();
    }
    else if (AssetType == "SoundWave")
    {
        FilterClass = USoundWave::StaticClass();
    }
    else if (AssetType == "ParticleSystem")
    {
        FilterClass = UParticleSystem::StaticClass();
    }
    else if (AssetType == "Blueprint")
    {
        FilterClass = UBlueprint::StaticClass();
    }
    else if (AssetType == "Skeleton")
    {
        FilterClass = USkeleton::StaticClass();
    }
    else if (AssetType == "PhysicsAsset")
    {
        FilterClass = UPhysicsAsset::StaticClass();
    }
    
    if (!FilterClass)
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", FString::Printf(TEXT("Unknown asset type: %s"), *AssetType));
        return Result;
    }
    
    TArray<FAssetData> FoundAssets;
    FTopLevelAssetPath ClassPath(FilterClass);
    AssetRegistry.GetAssetsByClass(ClassPath, FoundAssets, true);
    
    TArray<TSharedPtr<FJsonValue>> AssetsArray;
    
    for (const FAssetData& AssetData : FoundAssets)
    {
        FString PackagePath = AssetData.PackagePath.ToString();
        if (PackagePath.StartsWith("/Engine/") || PackagePath.Contains("/Plugins/"))
        {
            continue;
        }
        
        TSharedPtr<FJsonObject> AssetInfo = CreateAssetInfo(AssetData);
        AssetsArray.Add(MakeShareable(new FJsonValueObject(AssetInfo)));
    }
    
    Result->SetStringField("status", "success");
    Result->SetNumberField("count", AssetsArray.Num());
    Result->SetArrayField("assets", AssetsArray);
    
    return Result;
}

TSharedPtr<FJsonObject> FAssetScannerCommands::HandleGetAssetReferences(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString AssetPath;
    if (!Params->TryGetStringField("asset_path", AssetPath))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing asset_path parameter");
        return Result;
    }
    
    FAssetRegistryModule& AssetRegistryModule = FModuleManager::LoadModuleChecked<FAssetRegistryModule>("AssetRegistry");
    IAssetRegistry& AssetRegistry = AssetRegistryModule.Get();
    
    TArray<FName> Referencers;
    TArray<FName> Dependencies;
    
    AssetRegistry.GetReferencers(FName(*AssetPath), Referencers);
    AssetRegistry.GetDependencies(FName(*AssetPath), Dependencies);
    
    TArray<TSharedPtr<FJsonValue>> ReferencersArray;
    for (const FName& Ref : Referencers)
    {
        ReferencersArray.Add(MakeShareable(new FJsonValueString(Ref.ToString())));
    }
    
    TArray<TSharedPtr<FJsonValue>> DependenciesArray;
    for (const FName& Dep : Dependencies)
    {
        DependenciesArray.Add(MakeShareable(new FJsonValueString(Dep.ToString())));
    }
    
    TSharedPtr<FJsonObject> References = MakeShareable(new FJsonObject);
    References->SetArrayField("referencers", ReferencersArray);
    References->SetArrayField("dependencies", DependenciesArray);
    
    Result->SetStringField("status", "success");
    Result->SetObjectField("references", References);
    
    return Result;
}

TSharedPtr<FJsonObject> FAssetScannerCommands::HandleFindAssetsByPattern(const TSharedPtr<FJsonObject>& Params)
{
    TSharedPtr<FJsonObject> Result = MakeShareable(new FJsonObject);
    
    FString Pattern;
    if (!Params->TryGetStringField("pattern", Pattern))
    {
        Result->SetStringField("status", "error");
        Result->SetStringField("error", "Missing pattern parameter");
        return Result;
    }
    
    FString AssetType;
    Params->TryGetStringField("asset_type", AssetType);
    
    FAssetRegistryModule& AssetRegistryModule = FModuleManager::LoadModuleChecked<FAssetRegistryModule>("AssetRegistry");
    IAssetRegistry& AssetRegistry = AssetRegistryModule.Get();
    
    TArray<FAssetData> AllAssets;
    
    if (!AssetType.IsEmpty())
    {
        UClass* FilterClass = nullptr;
        if (AssetType == "SkeletalMesh") FilterClass = USkeletalMesh::StaticClass();
        else if (AssetType == "StaticMesh") FilterClass = UStaticMesh::StaticClass();
        else if (AssetType == "AnimSequence") FilterClass = UAnimSequence::StaticClass();
        else if (AssetType == "Texture2D") FilterClass = UTexture2D::StaticClass();
        else if (AssetType == "Material") FilterClass = UMaterial::StaticClass();
        
        if (FilterClass)
        {
            FTopLevelAssetPath ClassPath(FilterClass);
            AssetRegistry.GetAssetsByClass(ClassPath, AllAssets, true);
        }
    }
    else
    {
        AssetRegistry.GetAllAssets(AllAssets, true);
    }
    
    TArray<TSharedPtr<FJsonValue>> MatchingAssets;
    FString PatternLower = Pattern.ToLower();
    
    for (const FAssetData& AssetData : AllAssets)
    {
        FString AssetName = AssetData.AssetName.ToString();
        FString AssetNameLower = AssetName.ToLower();
        
        if (AssetNameLower.Contains(PatternLower))
        {
            FString PackagePath = AssetData.PackagePath.ToString();
            if (PackagePath.StartsWith("/Engine/") || PackagePath.Contains("/Plugins/"))
            {
                continue;
            }
            
            TSharedPtr<FJsonObject> AssetInfo = MakeShareable(new FJsonObject);
            AssetInfo->SetStringField("name", AssetName);
            AssetInfo->SetStringField("path", AssetData.ObjectPath.ToString());
            AssetInfo->SetStringField("asset_type", GetAssetTypeName(AssetData.GetClass()));
            
            MatchingAssets.Add(MakeShareable(new FJsonValueObject(AssetInfo)));
        }
    }
    
    Result->SetStringField("status", "success");
    Result->SetNumberField("count", MatchingAssets.Num());
    Result->SetArrayField("assets", MatchingAssets);
    
    return Result;
}

TSharedPtr<FJsonObject> FAssetScannerCommands::CreateAssetInfo(const FAssetData& AssetData)
{
    TSharedPtr<FJsonObject> AssetInfo = MakeShareable(new FJsonObject);
    
    AssetInfo->SetStringField("name", AssetData.AssetName.ToString());
    AssetInfo->SetStringField("path", AssetData.ObjectPath.ToString());
    AssetInfo->SetStringField("package_path", AssetData.PackagePath.ToString());
    AssetInfo->SetStringField("asset_type", GetAssetTypeName(AssetData.GetClass()));
    
    return AssetInfo;
}

FString FAssetScannerCommands::GetAssetTypeName(UClass* AssetClass)
{
    if (!AssetClass)
    {
        return TEXT("Unknown");
    }
    
    if (AssetClass == USkeletalMesh::StaticClass())
    {
        return TEXT("SkeletalMesh");
    }
    else if (AssetClass == UStaticMesh::StaticClass())
    {
        return TEXT("StaticMesh");
    }
    else if (AssetClass == UAnimSequence::StaticClass())
    {
        return TEXT("AnimSequence");
    }
    else if (AssetClass == UTexture2D::StaticClass())
    {
        return TEXT("Texture2D");
    }
    else if (AssetClass == UMaterial::StaticClass())
    {
        return TEXT("Material");
    }
    else if (AssetClass == UMaterialInstanceConstant::StaticClass())
    {
        return TEXT("MaterialInstanceConstant");
    }
    else if (AssetClass == USoundWave::StaticClass())
    {
        return TEXT("SoundWave");
    }
    else if (AssetClass == UParticleSystem::StaticClass())
    {
        return TEXT("ParticleSystem");
    }
    else if (AssetClass == UBlueprint::StaticClass())
    {
        return TEXT("Blueprint");
    }
    else if (AssetClass == USkeleton::StaticClass())
    {
        return TEXT("Skeleton");
    }
    else if (AssetClass == UPhysicsAsset::StaticClass())
    {
        return TEXT("PhysicsAsset");
    }
    
    return TEXT("Unknown");
}
