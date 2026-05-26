#include "BowlActor.h"
#include "TimerManager.h"

ABowlActor::ABowlActor()
{
    PrimaryActorTick.bCanEverTick = true;

    BowlMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("BowlMesh"));
    RootComponent = BowlMesh;
    BowlMesh->SetCollisionProfileName(TEXT("BlockAll"));

    BowlAudio = CreateDefaultSubobject<UAudioComponent>(TEXT("BowlAudio"));
    BowlAudio->SetupAttachment(BowlMesh);
    BowlAudio->bAutoActivate = false;
}

void ABowlActor::BeginPlay()
{
    Super::BeginPlay();

    SpawnLocation = GetActorLocation();

    if (BowlSound)
        BowlAudio->SetSound(BowlSound);

    BowlMesh->OnClicked.AddDynamic(this, &ABowlActor::OnBowlClicked);
    EnableInput(GetWorld()->GetFirstPlayerController());
}

void ABowlActor::OnBowlClicked(UPrimitiveComponent* Comp, FKey Key)
{
    if (!bCanStrike) return;
    bCanStrike = false;

    if (BowlAudio->IsPlaying())
        BowlAudio->Stop();
    BowlAudio->Play();

    GetWorldTimerManager().SetTimer(
        CooldownHandle, this, &ABowlActor::ResetCooldown, StrikeCooldown, false);
}

void ABowlActor::Tick(float DeltaTime)
{
    Super::Tick(DeltaTime);

    // Rotation
    AddActorLocalRotation(FRotator(0.f, RotationSpeed * DeltaTime, 0.f));

    // Float — sine wave on Z
    FloatTime += DeltaTime;
    float ZOffset = FloatAmplitude * FMath::Sin(FloatTime * FloatSpeed * UE_TWO_PI);
    SetActorLocation(FVector(SpawnLocation.X, SpawnLocation.Y, SpawnLocation.Z + ZOffset));
}

void ABowlActor::ResetCooldown()
{
    bCanStrike = true;
}
