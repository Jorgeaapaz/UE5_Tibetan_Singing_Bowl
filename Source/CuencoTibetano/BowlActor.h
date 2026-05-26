#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "Components/StaticMeshComponent.h"
#include "Components/AudioComponent.h"
#include "BowlActor.generated.h"

UCLASS()
class CUENCOTIBETANO_API ABowlActor : public AActor
{
    GENERATED_BODY()

public:
    ABowlActor();

protected:
    virtual void BeginPlay() override;

public:
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Bowl")
    UStaticMeshComponent* BowlMesh;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Bowl")
    UAudioComponent* BowlAudio;

    // Sound to play on click (assign in Blueprint/editor)
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Bowl")
    USoundBase* BowlSound;

    // Cooldown between clicks (seconds)
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Bowl")
    float StrikeCooldown = 0.3f;

    // Rotation speed in degrees per second
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Bowl|Rotation")
    float RotationSpeed = 30.0f;

    // Float oscillation speed (cycles per second)
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Bowl|Float", meta = (ClampMin = "0.01"))
    float FloatSpeed = 0.5f;

    // Max vertical displacement above and below spawn Z (cm)
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Bowl|Float", meta = (ClampMin = "0.0"))
    float FloatAmplitude = 15.0f;

    virtual void Tick(float DeltaTime) override;

private:
    FTimerHandle CooldownHandle;
    bool bCanStrike = true;
    float FloatTime = 0.0f;
    FVector SpawnLocation;

    UFUNCTION()
    void OnBowlClicked(UPrimitiveComponent* Comp, FKey Key);

    void ResetCooldown();
};
