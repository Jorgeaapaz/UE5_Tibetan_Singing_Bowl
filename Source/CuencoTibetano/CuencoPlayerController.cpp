#include "CuencoPlayerController.h"
#include "Camera/CameraActor.h"
#include "EngineUtils.h"
#include "GameFramework/GameUserSettings.h"

ACuencoPlayerController::ACuencoPlayerController()
{
    bShowMouseCursor = true;
    bEnableClickEvents = true;
    bEnableTouchEvents = false;
    DefaultMouseCursor = EMouseCursor::Default;
}

void ACuencoPlayerController::BeginPlay()
{
    Super::BeginPlay();

    // Force 400x300 windowed — runs only in packaged builds, not PIE
#if !WITH_EDITOR
    if (UGameUserSettings* Settings = GEngine ? GEngine->GetGameUserSettings() : nullptr)
    {
        Settings->SetScreenResolution(FIntPoint(400, 300));
        Settings->SetFullscreenMode(EWindowMode::Windowed);
        Settings->ApplyResolutionSettings(false);
        Settings->SaveSettings();
    }
#endif

    for (ACameraActor* Cam : TActorRange<ACameraActor>(GetWorld()))
    {
        SetViewTarget(Cam);
        break;
    }
}
