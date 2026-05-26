#include "CuencoGameMode.h"
#include "CuencoPlayerController.h"

ACuencoGameMode::ACuencoGameMode()
{
    PlayerControllerClass = ACuencoPlayerController::StaticClass();
    DefaultPawnClass = nullptr;
}
