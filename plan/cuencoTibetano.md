# CuencoTibetano — Build Plan
**Engine:** Unreal Engine 5.6.1 | **Language:** C++ | **Platform:** Windows 11 | **Window:** 800 × 600 px
**Use Case:** When the user cliks in the bowl an mp3 sound shuld play.
If the user clcks the bowl again, and the sound is still playing, the sound should reset and the sound should start again.
The background should be a horizontal gradient from blue to light blue.
---

## Prerequisites

- Visual Studio 2022 with **Desktop development with C++** workload
- Windows SDK **10.0.22621** or later
- Unreal Engine **5.6.1** installed via Epic Games Launcher
- Use Tibetan Singing Bowl asset .fbx Mesh and materials from "C:\ProgramData\Epic\EpicGamesLauncher\VaultCache\FabLibrary\Wooden_Bowl-cbc699e1\fbx\high\wooden_bowl_tk5kdiqiw_hi_extracted"

---

## Phase 1 — Project Setup

1. Open Epic Games Launcher → Launch UE 5.6.1.
2. Create a new **C++ / Blank** project (no Starter Content).
   - Name: `CuencoTibetano`
   - Path: `D:\UnrealProjects\UE5\CuencoTibetano`
3. Configure window size — edit `Config/DefaultEngine.ini`:

```ini
[/Script/Engine.GameUserSettings]
ResolutionSizeX=800
ResolutionSizeY=600
FullscreenMode=2
bUseVSync=false
```

4. Configure target platform — edit `Config/DefaultGame.ini`:

```ini
[/Script/EngineSettings.GeneralProjectSettings]
ProjectName=CuencoTibetano
```

5. In **Project Settings → Windows**, disable the splash screen and set the default map.

---

## Phase 2 — 3D Assets

### Option A — Marketplace (fastest)
- Use Tibetan Singing Bowl asset .fbx Mesh and materials from "C:\ProgramData\Epic\EpicGamesLauncher\VaultCache\FabLibrary\Wooden_Bowl-cbc699e1\fbx\high\wooden_bowl_tk5kdiqiw_hi_extracted"

### Import into UE5
1. Drag FBX files into `Content/Meshes/`.
2. Import settings: **Generate Lightmap UVs = true**, **Collision = Simple**.
3. Import Materials from fbx at "C:\ProgramData\Epic\EpicGamesLauncher\VaultCache\FabLibrary\Wooden_Bowl-cbc699e1\fbx\high\wooden_bowl_tk5kdiqiw_hi_extracted"


---

## Phase 3 — Audio

1. Use the mp3 file at `D:\Music\Mindfulness\chakra-5-bowl-39233.mp3`.
2. Drag the `.mp3` into `Content/Audio/`.
3. Right-click the Sound Wave → **Create Cue** → open the Sound Cue editor.
4. Add a **Modulator** node between the Wave Player and Output:
   - Pitch Min: 0.97, Pitch Max: 1.03 (subtle variation per strike).
5. (Optional) Add a **Reverb** submix for ambient tail.

---

## Phase 4 — C++ Actor Logic

### Files to create
- `Source/CuencoTibetano/BowlActor.h`
- `Source/CuencoTibetano/BowlActor.cpp`

### BowlActor.h (outline)

```cpp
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
    // Mesh
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly) UStaticMeshComponent* BowlMesh;

    // Audio
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly) UAudioComponent* BowlAudio;

    // Cooldown between strikes (seconds)
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="Bowl") float StrikeCooldown = 0.5f;

private:
    bool bCanStrike = true;

    UFUNCTION() void OnBowlClicked(UPrimitiveComponent* Comp, FKey Key);
    void ResetCooldown();
};
```

### BowlActor.cpp (outline)

```cpp
#include "BowlActor.h"
#include "TimerManager.h"

ABowlActor::ABowlActor()
{
    PrimaryActorTick.bCanEverTick = false;

    BowlMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("BowlMesh"));
    RootComponent = BowlMesh;

    BowlAudio = CreateDefaultSubobject<UAudioComponent>(TEXT("BowlAudio"));
    BowlAudio->SetupAttachment(BowlMesh);
    BowlAudio->bAutoActivate = false;
}

void ABowlActor::BeginPlay()
{
    Super::BeginPlay();

    // Enable click detection
    BowlMesh->OnClicked.AddDynamic(this, &ABowlActor::OnBowlClicked);
    EnableInput(GetWorld()->GetFirstPlayerController());
}

void ABowlActor::OnBowlClicked(UPrimitiveComponent* Comp, FKey Key)
{
    if (!bCanStrike) return;
    bCanStrike = false;

    // If already playing, restart from the beginning; otherwise just play
    if (BowlAudio->IsPlaying())
        BowlAudio->Stop();
    BowlAudio->Play();

    GetWorldTimerManager().SetTimer(
        FTimerHandle{}, this, &ABowlActor::ResetCooldown, StrikeCooldown, false);
}

void ABowlActor::ResetCooldown()
{
    bCanStrike = true;
}
```

---

## Phase 5 — Scene & Camera Setup (Level Blueprint / Editor)

1. **Place** `BP_BowlActor` (Blueprint child of `ABowlActor`) at world origin.
2. **Camera** — Add a `CameraActor` at position `(-80, 0, 60)`, looking at bowl, FOV 60 degrees.
   - Or use a `SpringArm + Camera` attached to a Pawn for optional orbit.
3. **Lighting rig:**
   - Directional Light: Intensity 5, angle -45° / 30° yaw (warm white).
   - Point Light above bowl: Intensity 500, color warm amber.
   - Sky Light (baked or real-time) for ambient fill.
4. **Post Process Volume** (unbounded):
   - Bloom: Intensity 0.4.
   - Ambient Occlusion: Intensity 0.5, Radius 50.
5. **Game Mode** — Create `BP_CuencoGameMode`, set `Default Pawn Class = None`.
   - In PlayerController: `bShowMouseCursor = true`, `bEnableClickEvents = true`.

---

## Phase 6 — Package & Deploy (Windows 11)

1. **File → Package Project → Windows (64-bit)**.
2. Choose output folder, e.g. `D:\UnrealProjects\UE5\CuencoTibetano\Build\`.
3. In **Project Settings → Packaging**:
   - Build Configuration: `Shipping`.
   - Include audio plugins as needed.
   - Uncheck `Use pak file` only if you want loose files for debugging.
4. The output `CuencoTibetano.exe` runs standalone on Windows 11 — no UE install required.

---

## Phase 7 — Optional Polish

| Feature | How |
|---|---|
| Particle ring on hit | Niagara burst emitter, spawn at bowl rim socket on strike |
| Camera orbit | Right-mouse drag → add mouse delta to SpringArm yaw/pitch |
| Sound reverb tail | Add Reverb Send to a Reverb Submix in the Sound Cue |
| Glow rim after strike | Dynamic Material Instance, set EmissiveMultiplier param via timeline, fade from 1→0 over 2s |
| HDRI background | Import an HDRI into a Sky Sphere material for a clean studio look |

---

## File Structure Reference

```
CuencoTibetano/
├── Config/
│   ├── DefaultEngine.ini      <- window size, vsync
│   └── DefaultGame.ini        <- project name, maps
├── Content/
│   ├── Meshes/
│   │   └── SM_Bowl.uasset
│   ├── Materials/
│   │   └── M_Bowl.uasset
│   ├── Audio/
│   │   ├── SW_BowlStrike.uasset
│   │   └── SC_BowlStrike.uasset  <- Sound Cue
│   ├── Blueprints/
│   │   ├── BP_BowlActor.uasset
│   │   ├── BP_CuencoGameMode.uasset
│   │   └── BP_CuencoPlayerController.uasset
│   └── Maps/
│       └── MainMap.umap
├── Source/
│   └── CuencoTibetano/
│       ├── BowlActor.h
│       ├── BowlActor.cpp
│       ├── CuencoTibetano.Build.cs
│       └── CuencoTibetanoGameModeBase.h/.cpp
└── plan/
    └── cuencoTibetano.md       <- this file
```

---

*Plan generated with Claude · May 2026*
