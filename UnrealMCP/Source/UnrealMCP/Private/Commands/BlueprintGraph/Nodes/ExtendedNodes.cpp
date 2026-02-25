#include "Commands/BlueprintGraph/Nodes/ExtendedNodes.h"
#include "Commands/BlueprintGraph/Nodes/NodeCreatorUtils.h"
#include "K2Node_CallFunction.h"
#include "K2Node_MathExpression.h"
#include "K2Node_Composite.h"
#include "K2Node_MacroInstance.h"
#include "K2Node_DynamicCast.h"
#include "K2Node_VariableGet.h"
#include "K2Node_VariableSet.h"
#include "K2Node_ArrayNode.h"
#include "K2Node_MapNode.h"
#include "K2Node_Set.h"
#include "K2Node_InputAction.h"
#include "K2Node_InputAxis.h"
#include "K2Node_InputTouch.h"
#include "K2Node_Delay.h"
#include "K2Node_Timeline.h"
#include "K2Node_ComponentBoundEvent.h"
#include "K2Node_AsyncAction.h"
#include "EdGraphSchema_K2.h"
#include "Kismet/KismetMathLibrary.h"
#include "Kismet/KismetStringLibrary.h"
#include "Kismet/KismetArrayLibrary.h"
#include "Kismet/GameplayStatics.h"
#include "GameFramework/Actor.h"
#include "Components/SceneComponent.h"
#include "Json.h"

void FExtendedNodeCreator::SetNodePosition(UK2Node* Node, const TSharedPtr<FJsonObject>& Params)
{
    if (!Node || !Params.IsValid())
    {
        return;
    }
    
    double PosX = 0.0;
    double PosY = 0.0;
    Params->TryGetNumberField(TEXT("pos_x"), PosX);
    Params->TryGetNumberField(TEXT("pos_y"), PosY);
    
    Node->NodePosX = static_cast<int32>(PosX);
    Node->NodePosY = static_cast<int32>(PosY);
}

void FExtendedNodeCreator::InitializeNode(UK2Node* Node, UEdGraph* Graph)
{
    if (!Node || !Graph)
    {
        return;
    }
    
    Node->AllocateDefaultPins();
    Node->ReconstructNode();
    Graph->NotifyGraphChanged();
}

// ============================================================
// MATH OPERATIONS IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateMathAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* AddNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!AddNode) return nullptr;
    
    FString PinType;
    if (Params->TryGetStringField(TEXT("pin_type"), PinType))
    {
        if (PinType.Equals(TEXT("int")))
        {
            AddNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Add_IntInt), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("float")))
        {
            AddNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Add_FloatFloat), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("vector")))
        {
            AddNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Add_VectorVector), UKismetMathLibrary::StaticClass());
        }
        else
        {
            AddNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Add_FloatFloat), UKismetMathLibrary::StaticClass());
        }
    }
    else
    {
        AddNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Add_FloatFloat), UKismetMathLibrary::StaticClass());
    }
    
    SetNodePosition(AddNode, Params);
    Graph->AddNode(AddNode, true, false);
    InitializeNode(AddNode, Graph);
    
    return AddNode;
}

UK2Node* FExtendedNodeCreator::CreateMathSubtractNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* SubNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!SubNode) return nullptr;
    
    FString PinType;
    if (Params->TryGetStringField(TEXT("pin_type"), PinType))
    {
        if (PinType.Equals(TEXT("int")))
        {
            SubNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Subtract_IntInt), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("float")))
        {
            SubNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Subtract_FloatFloat), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("vector")))
        {
            SubNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Subtract_VectorVector), UKismetMathLibrary::StaticClass());
        }
        else
        {
            SubNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Subtract_FloatFloat), UKismetMathLibrary::StaticClass());
        }
    }
    else
    {
        SubNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Subtract_FloatFloat), UKismetMathLibrary::StaticClass());
    }
    
    SetNodePosition(SubNode, Params);
    Graph->AddNode(SubNode, true, false);
    InitializeNode(SubNode, Graph);
    
    return SubNode;
}

UK2Node* FExtendedNodeCreator::CreateMathMultiplyNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* MulNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!MulNode) return nullptr;
    
    FString PinType;
    if (Params->TryGetStringField(TEXT("pin_type"), PinType))
    {
        if (PinType.Equals(TEXT("int")))
        {
            MulNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Multiply_IntInt), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("float")))
        {
            MulNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Multiply_FloatFloat), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("vector")))
        {
            MulNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Multiply_VectorVector), UKismetMathLibrary::StaticClass());
        }
        else
        {
            MulNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Multiply_FloatFloat), UKismetMathLibrary::StaticClass());
        }
    }
    else
    {
        MulNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Multiply_FloatFloat), UKismetMathLibrary::StaticClass());
    }
    
    SetNodePosition(MulNode, Params);
    Graph->AddNode(MulNode, true, false);
    InitializeNode(MulNode, Graph);
    
    return MulNode;
}

UK2Node* FExtendedNodeCreator::CreateMathDivideNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* DivNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!DivNode) return nullptr;
    
    FString PinType;
    if (Params->TryGetStringField(TEXT("pin_type"), PinType))
    {
        if (PinType.Equals(TEXT("int")))
        {
            DivNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Divide_IntInt), UKismetMathLibrary::StaticClass());
        }
        else if (PinType.Equals(TEXT("float")))
        {
            DivNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Divide_FloatFloat), UKismetMathLibrary::StaticClass());
        }
        else
        {
            DivNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Divide_FloatFloat), UKismetMathLibrary::StaticClass());
        }
    }
    else
    {
        DivNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Divide_FloatFloat), UKismetMathLibrary::StaticClass());
    }
    
    SetNodePosition(DivNode, Params);
    Graph->AddNode(DivNode, true, false);
    InitializeNode(DivNode, Graph);
    
    return DivNode;
}

UK2Node* FExtendedNodeCreator::CreateMathClampNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* ClampNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!ClampNode) return nullptr;
    
    ClampNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Clamp), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(ClampNode, Params);
    Graph->AddNode(ClampNode, true, false);
    InitializeNode(ClampNode, Graph);
    
    return ClampNode;
}

UK2Node* FExtendedNodeCreator::CreateMathLerpNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* LerpNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!LerpNode) return nullptr;
    
    LerpNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Lerp), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(LerpNode, Params);
    Graph->AddNode(LerpNode, true, false);
    InitializeNode(LerpNode, Graph);
    
    return LerpNode;
}

UK2Node* FExtendedNodeCreator::CreateMathRandomFloatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* RandNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!RandNode) return nullptr;
    
    RandNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, RandomFloat), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(RandNode, Params);
    Graph->AddNode(RandNode, true, false);
    InitializeNode(RandNode, Graph);
    
    return RandNode;
}

UK2Node* FExtendedNodeCreator::CreateMathRandomIntegerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* RandNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!RandNode) return nullptr;
    
    RandNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, RandomInteger), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(RandNode, Params);
    Graph->AddNode(RandNode, true, false);
    InitializeNode(RandNode, Graph);
    
    return RandNode;
}

UK2Node* FExtendedNodeCreator::CreateMathAbsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* AbsNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!AbsNode) return nullptr;
    
    AbsNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Abs), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(AbsNode, Params);
    Graph->AddNode(AbsNode, true, false);
    InitializeNode(AbsNode, Graph);
    
    return AbsNode;
}

UK2Node* FExtendedNodeCreator::CreateMathMinNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* MinNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!MinNode) return nullptr;
    
    MinNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Min), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(MinNode, Params);
    Graph->AddNode(MinNode, true, false);
    InitializeNode(MinNode, Graph);
    
    return MinNode;
}

UK2Node* FExtendedNodeCreator::CreateMathMaxNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* MaxNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!MaxNode) return nullptr;
    
    MaxNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, Max), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(MaxNode, Params);
    Graph->AddNode(MaxNode, true, false);
    InitializeNode(MaxNode, Graph);
    
    return MaxNode;
}

// ============================================================
// STRING OPERATIONS IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateStringConcatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* ConcatNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!ConcatNode) return nullptr;
    
    ConcatNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetStringLibrary, Concat_StrStr), UKismetStringLibrary::StaticClass());
    
    SetNodePosition(ConcatNode, Params);
    Graph->AddNode(ConcatNode, true, false);
    InitializeNode(ConcatNode, Graph);
    
    return ConcatNode;
}

UK2Node* FExtendedNodeCreator::CreateStringLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* LenNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!LenNode) return nullptr;
    
    LenNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetStringLibrary, Len), UKismetStringLibrary::StaticClass());
    
    SetNodePosition(LenNode, Params);
    Graph->AddNode(LenNode, true, false);
    InitializeNode(LenNode, Graph);
    
    return LenNode;
}

UK2Node* FExtendedNodeCreator::CreateStringContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* ContainsNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!ContainsNode) return nullptr;
    
    ContainsNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetStringLibrary, Contains), UKismetStringLibrary::StaticClass());
    
    SetNodePosition(ContainsNode, Params);
    Graph->AddNode(ContainsNode, true, false);
    InitializeNode(ContainsNode, Graph);
    
    return ContainsNode;
}

UK2Node* FExtendedNodeCreator::CreateStringToUpperNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* ToUpperNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!ToUpperNode) return nullptr;
    
    ToUpperNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetStringLibrary, ToUpper), UKismetStringLibrary::StaticClass());
    
    SetNodePosition(ToUpperNode, Params);
    Graph->AddNode(ToUpperNode, true, false);
    InitializeNode(ToUpperNode, Graph);
    
    return ToUpperNode;
}

UK2Node* FExtendedNodeCreator::CreateStringToLowerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* ToLowerNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!ToLowerNode) return nullptr;
    
    ToLowerNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetStringLibrary, ToLower), UKismetStringLibrary::StaticClass());
    
    SetNodePosition(ToLowerNode, Params);
    Graph->AddNode(ToLowerNode, true, false);
    InitializeNode(ToLowerNode, Graph);
    
    return ToLowerNode;
}

// ============================================================
// DELAY / TIMING IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateDelayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_Delay* DelayNode = NewObject<UK2Node_Delay>(Graph);
    if (!DelayNode) return nullptr;
    
    SetNodePosition(DelayNode, Params);
    Graph->AddNode(DelayNode, true, false);
    InitializeNode(DelayNode, Graph);
    
    double Duration = 1.0;
    if (Params->TryGetNumberField(TEXT("duration"), Duration))
    {
        if (UEdGraphPin* DurationPin = DelayNode->FindPin(TEXT("Duration")))
        {
            DurationPin->DefaultValue = FString::SanitizeFloat(Duration);
        }
    }
    
    return DelayNode;
}

// ============================================================
// FLOW CONTROL IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateForEachLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    static const FName MacroName = TEXT("ForEachLoop");
    
    UK2Node_MacroInstance* ForEachNode = NewObject<UK2Node_MacroInstance>(Graph);
    if (!ForEachNode) return nullptr;
    
    SetNodePosition(ForEachNode, Params);
    Graph->AddNode(ForEachNode, true, false);
    InitializeNode(ForEachNode, Graph);
    
    return ForEachNode;
}

UK2Node* FExtendedNodeCreator::CreateForLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    static const FName MacroName = TEXT("ForLoop");
    
    UK2Node_MacroInstance* ForLoopNode = NewObject<UK2Node_MacroInstance>(Graph);
    if (!ForLoopNode) return nullptr;
    
    SetNodePosition(ForLoopNode, Params);
    Graph->AddNode(ForLoopNode, true, false);
    InitializeNode(ForLoopNode, Graph);
    
    return ForLoopNode;
}

UK2Node* FExtendedNodeCreator::CreateWhileLoopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    static const FName MacroName = TEXT("WhileLoop");
    
    UK2Node_MacroInstance* WhileNode = NewObject<UK2Node_MacroInstance>(Graph);
    if (!WhileNode) return nullptr;
    
    SetNodePosition(WhileNode, Params);
    Graph->AddNode(WhileNode, true, false);
    InitializeNode(WhileNode, Graph);
    
    return WhileNode;
}

// ============================================================
// ACTOR / COMPONENT IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateGetOwnerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* GetOwnerNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!GetOwnerNode) return nullptr;
    
    GetOwnerNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UActorComponent, GetOwner), UActorComponent::StaticClass());
    
    SetNodePosition(GetOwnerNode, Params);
    Graph->AddNode(GetOwnerNode, true, false);
    InitializeNode(GetOwnerNode, Graph);
    
    return GetOwnerNode;
}

UK2Node* FExtendedNodeCreator::CreateGetComponentByClassNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* GetComponentNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!GetComponentNode) return nullptr;
    
    GetComponentNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(AActor, GetComponentByClass), AActor::StaticClass());
    
    SetNodePosition(GetComponentNode, Params);
    Graph->AddNode(GetComponentNode, true, false);
    InitializeNode(GetComponentNode, Graph);
    
    return GetComponentNode;
}

UK2Node* FExtendedNodeCreator::CreateGetActorLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* GetLocNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!GetLocNode) return nullptr;
    
    GetLocNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(AActor, K2_GetActorLocation), AActor::StaticClass());
    
    SetNodePosition(GetLocNode, Params);
    Graph->AddNode(GetLocNode, true, false);
    InitializeNode(GetLocNode, Graph);
    
    return GetLocNode;
}

UK2Node* FExtendedNodeCreator::CreateGetActorRotationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* GetRotNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!GetRotNode) return nullptr;
    
    GetRotNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(AActor, K2_GetActorRotation), AActor::StaticClass());
    
    SetNodePosition(GetRotNode, Params);
    Graph->AddNode(GetRotNode, true, false);
    InitializeNode(GetRotNode, Graph);
    
    return GetRotNode;
}

// ============================================================
// UTILITY IMPLEMENTATION
// ============================================================

UK2Node* FExtendedNodeCreator::CreateBreakVectorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* BreakVecNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!BreakVecNode) return nullptr;
    
    BreakVecNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, BreakVector), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(BreakVecNode, Params);
    Graph->AddNode(BreakVecNode, true, false);
    InitializeNode(BreakVecNode, Graph);
    
    return BreakVecNode;
}

UK2Node* FExtendedNodeCreator::CreateMakeVectorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* MakeVecNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!MakeVecNode) return nullptr;
    
    MakeVecNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, MakeVector), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(MakeVecNode, Params);
    Graph->AddNode(MakeVecNode, true, false);
    InitializeNode(MakeVecNode, Graph);
    
    double X = 0.0, Y = 0.0, Z = 0.0;
    if (Params->TryGetNumberField(TEXT("x"), X))
    {
        if (UEdGraphPin* XPin = MakeVecNode->FindPin(TEXT("X")))
        {
            XPin->DefaultValue = FString::SanitizeFloat(X);
        }
    }
    if (Params->TryGetNumberField(TEXT("y"), Y))
    {
        if (UEdGraphPin* YPin = MakeVecNode->FindPin(TEXT("Y")))
        {
            YPin->DefaultValue = FString::SanitizeFloat(Y);
        }
    }
    if (Params->TryGetNumberField(TEXT("z"), Z))
    {
        if (UEdGraphPin* ZPin = MakeVecNode->FindPin(TEXT("Z")))
        {
            ZPin->DefaultValue = FString::SanitizeFloat(Z);
        }
    }
    
    return MakeVecNode;
}

UK2Node* FExtendedNodeCreator::CreateBreakRotatorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* BreakRotNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!BreakRotNode) return nullptr;
    
    BreakRotNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, BreakRotator), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(BreakRotNode, Params);
    Graph->AddNode(BreakRotNode, true, false);
    InitializeNode(BreakRotNode, Graph);
    
    return BreakRotNode;
}

UK2Node* FExtendedNodeCreator::CreateMakeRotatorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* MakeRotNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!MakeRotNode) return nullptr;
    
    MakeRotNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetMathLibrary, MakeRotator), UKismetMathLibrary::StaticClass());
    
    SetNodePosition(MakeRotNode, Params);
    Graph->AddNode(MakeRotNode, true, false);
    InitializeNode(MakeRotNode, Graph);
    
    return MakeRotNode;
}

UK2Node* FExtendedNodeCreator::CreateIsValidNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params)
{
    if (!Graph || !Params.IsValid()) return nullptr;
    
    UK2Node_CallFunction* IsValidNode = NewObject<UK2Node_CallFunction>(Graph);
    if (!IsValidNode) return nullptr;
    
    IsValidNode->FunctionReference.SetExternalMember(GET_FUNCTION_NAME_CHECKED(UKismetSystemLibrary, IsValid), UKismetSystemLibrary::StaticClass());
    
    SetNodePosition(IsValidNode, Params);
    Graph->AddNode(IsValidNode, true, false);
    InitializeNode(IsValidNode, Graph);
    
    return IsValidNode;
}

// Placeholder implementations for remaining node types
UK2Node* FExtendedNodeCreator::CreateMathModuloNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMathPowerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMathSqrtNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMathSinNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMathCosNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMathTanNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateVectorOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateRotatorOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateTransformOperationsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringStartsWithNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringEndsWithNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringReplaceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringSplitNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringTrimNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStringFormatNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayRemoveAtIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayGetNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayFindNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayInsertNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayResizeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayLastIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateArrayIsValidIndexNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapFindNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapKeysNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapValuesNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMapClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetAddNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetRemoveNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetContainsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetLengthNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetClearNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetToArrayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateReplicationNotifyNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMulticastDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBindDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateUnbindDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBroadcastDelegateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateIsServerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateIsClientNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateHasAuthorityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSwitchHasAuthorityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateInputActionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateInputAxisNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateInputTouchNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateEnhancedInputActionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateInputMappingContextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateRetriggerableDelayNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetTimerByEventNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetTimerByFunctionNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateClearTimerNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetGameTimeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetDeltaTimeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateForEachLoopWithBreakNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateDoOnceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateDoNNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateFlipFlopNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMultiGateNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetAllActorsOfClassNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetActorLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetActorRotationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateLineTraceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSphereTraceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateOverlapActorsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateAddImpulseNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateAddForceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetSimulatePhysicsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetPhysicsLinearVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetPhysicsAngularVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetPhysicsLinearVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetPhysicsAngularVelocityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateCreateWidgetNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateAddToViewportNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateRemoveFromParentNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetVisibilityNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetTextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetTextNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBindWidgetEventNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreatePlaySoundAtLocationNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreatePlaySoundAttachedNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStopSoundNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetSoundVolumeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreatePlayMontageNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateStopMontageNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetAnimInstanceNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetAnimBlueprintNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateRunBehaviorTreeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetBlackboardNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSetBlackboardValueNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetBlackboardValueNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateAI_moveToNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateHasTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateAddTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateRemoveTagNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetAllTagsNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBreakStructNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMakeStructNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBreakTransformNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMakeTransformNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateBreakColorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateMakeColorNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateGetTypeNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateSoftObjectRefNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateHardObjectRefNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
UK2Node* FExtendedNodeCreator::CreateClassCastNode(UEdGraph* Graph, const TSharedPtr<FJsonObject>& Params) { return nullptr; }
