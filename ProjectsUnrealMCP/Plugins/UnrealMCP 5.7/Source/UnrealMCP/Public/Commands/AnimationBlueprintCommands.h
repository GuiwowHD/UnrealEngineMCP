#pragma once

#include "CoreMinimal.h"
#include "Json.h"

/**
 * Animation Blueprint Commands for Unreal MCP
 * 
 * Provides commands for creating and managing animation blueprints:
 * - create_animation_blueprint: Create a new animation blueprint
 * - create_animation_state_machine: Create a state machine in anim blueprint
 * - create_animation_state: Create an animation state
 * - create_animation_transition: Create a state transition
 * - create_blend_space: Create a blend space
 * - add_animation_notify: Add an animation notify
 * - set_animation_blueprint_setting: Set animation blueprint settings
 */
class UNREALMCP_API FAnimationBlueprintCommands
{
public:
    FAnimationBlueprintCommands();
    
    TSharedPtr<FJsonObject> HandleCommand(const FString& CommandType, const TSharedPtr<FJsonObject>& Params);
    
private:
    TArray<FString> RegisteredCommands;
    
    void RegisterCommand(const FString& CommandName);
    
    TSharedPtr<FJsonObject> HandleCreateAnimationBlueprint(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCreateStateMachine(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCreateAnimationState(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCreateAnimationTransition(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleCreateBlendSpace(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleAddAnimationNotify(const TSharedPtr<FJsonObject>& Params);
    TSharedPtr<FJsonObject> HandleSetAnimBlueprintSetting(const TSharedPtr<FJsonObject>& Params);
};
