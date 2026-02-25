#pragma once

#include "CoreMinimal.h"
#include "EdGraph/EdGraph.h"
#include "K2Node.h"
#include "Json.h"

/**
 * Extended node types for UE5.7+
 * 
 * This class provides additional Blueprint node types beyond the core set:
 * - Math operations (Add, Subtract, Multiply, Divide, etc.)
 * - String operations (Concat, Length, Contains, etc.)
 * - Array operations (Add, Remove, Get, Length, Clear, etc.)
 * - Map operations (Add, Remove, Find, Keys, Values, etc.)
 * - Set operations (Add, Remove, Contains, Length, etc.)
 * - Network/Replication nodes
 * - Input/Enhanced Input nodes
 * - Gameplay Ability System nodes
 * - AI/Behavior Tree nodes
 * - Animation Blueprint nodes
 * - UI/UMG nodes
 * - Audio nodes
 * - Physics nodes
 * - Niagara VFX nodes
 */
class FExtendedNodeCreator
{
public:
    // ============================================================
    // MATH OPERATIONS
    // ============================================================
    
    static UK2Node* CreateMathAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathSubtractNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathMultiplyNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathDivideNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathModuloNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathPowerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathSqrtNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathAbsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathClampNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathMinNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathMaxNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathLerpNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathRandomFloatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathRandomIntegerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathSinNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathCosNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMathTanNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateVectorOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateRotatorOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateTransformOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // STRING OPERATIONS
    // ============================================================
    
    static UK2Node* CreateStringConcatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringStartsWithNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringEndsWithNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringReplaceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringSplitNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringToUpperNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringToLowerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringTrimNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStringFormatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // ARRAY OPERATIONS
    // ============================================================
    
    static UK2Node* CreateArrayAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayRemoveAtIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayGetNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayFindNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayInsertNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayResizeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayLastIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateArrayIsValidIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // MAP (DICTIONARY) OPERATIONS
    // ============================================================
    
    static UK2Node* CreateMapAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapFindNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapKeysNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapValuesNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMapClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // SET OPERATIONS
    // ============================================================
    
    static UK2Node* CreateSetAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetToArrayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // NETWORK / REPLICATION
    // ============================================================
    
    static UK2Node* CreateReplicationNotifyNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMulticastDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBindDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateUnbindDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBroadcastDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateIsServerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateIsClientNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateHasAuthorityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSwitchHasAuthorityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // INPUT / ENHANCED INPUT
    // ============================================================
    
    static UK2Node* CreateInputActionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateInputAxisNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateInputTouchNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateEnhancedInputActionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateInputMappingContextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // DELAY / TIMING
    // ============================================================
    
    static UK2Node* CreateDelayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateRetriggerableDelayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetTimerByEventNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetTimerByFunctionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateClearTimerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetGameTimeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetDeltaTimeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // FLOW CONTROL (EXTENDED)
    // ============================================================
    
    static UK2Node* CreateForEachLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateForEachLoopWithBreakNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateForLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateWhileLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateDoOnceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateDoNNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateFlipFlopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMultiGateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateDelayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // ACTOR / COMPONENT
    // ============================================================
    
    static UK2Node* CreateGetOwnerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetComponentByClassNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetAllActorsOfClassNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetActorLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetActorRotationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetActorLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetActorRotationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateLineTraceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSphereTraceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateOverlapActorsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // PHYSICS
    // ============================================================
    
    static UK2Node* CreateAddImpulseNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateAddForceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetSimulatePhysicsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetPhysicsLinearVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetPhysicsAngularVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetPhysicsLinearVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetPhysicsAngularVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // UI / UMG
    // ============================================================
    
    static UK2Node* CreateCreateWidgetNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateAddToViewportNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateRemoveFromParentNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetVisibilityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetTextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetTextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBindWidgetEventNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // AUDIO
    // ============================================================
    
    static UK2Node* CreatePlaySoundAtLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreatePlaySoundAttachedNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStopSoundNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetSoundVolumeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // ANIMATION
    // ============================================================
    
    static UK2Node* CreatePlayMontageNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateStopMontageNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetAnimInstanceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetAnimBlueprintNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // AI / BEHAVIOR TREE
    // ============================================================
    
    static UK2Node* CreateRunBehaviorTreeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetBlackboardNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSetBlackboardValueNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetBlackboardValueNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateAI_moveToNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // GAMEPLAY TAGS
    // ============================================================
    
    static UK2Node* CreateHasTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateAddTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateRemoveTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetAllTagsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
    // ============================================================
    // UTILITY
    // ============================================================
    
    static UK2Node* CreateBreakStructNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMakeStructNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBreakVectorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMakeVectorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBreakRotatorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMakeRotatorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBreakTransformNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMakeTransformNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateBreakColorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateMakeColorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateGetTypeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateIsValidNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateSoftObjectRefNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateHardObjectRefNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    static UK2Node* CreateClassCastNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params);
    
private:
    static void SetNodePosition(UK2Node* Node, const TSharedPtr<FJsonObject>& Params);
    static void InitializeNode(UK2Node* Node, UEdGraph* Graph);
};
