#pragma once

#include "CoreMinimal.h"
#include "Json.h"

/**
 * Asset Scanner Commands for Unreal MCP
 * 
 * Provides commands for scanning and discovering project assets:
 * - scan_all_assets: Scan all assets in the project
 * - scan_assets_by_type: Scan assets of a specific type
 * - get_asset_references: Get references for a specific asset
 * - find_assets_by_pattern: Find assets matching a pattern
 */
class UNREALMCP_API FAssetScannerCommands
{
public:
    FAssetScannerCommands();
    
    TSharedPtr<FJsonObject> HandleCommand(const FString& CommandType, const TSharedPtr<FJsonObject>& Params);
    
private:
    TArray<FString> RegisteredCommands;
    
    void RegisterCommand(const FString& CommandName);
    
    TSharedPtr<FJsonObject> HandleScanAllAssets(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleScanAssetsByType(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleGetAssetReferences(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleFindAssetsByPattern(const TSharedPtr<FJsonObject>& Params);
    
    TSharedPtr<FJsonObject> CreateAssetInfo(const FAssetData& AssetData);
    FString GetAssetTypeName(UClass* AssetClass);
};
