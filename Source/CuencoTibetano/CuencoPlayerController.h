#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "CuencoPlayerController.generated.h"

UCLASS()
class CUENCOTIBETANO_API ACuencoPlayerController : public APlayerController
{
    GENERATED_BODY()

public:
    ACuencoPlayerController();

protected:
    virtual void BeginPlay() override;
};
