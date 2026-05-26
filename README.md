# Cuenco Tibetano

An interactive Tibetan singing bowl built with Unreal Engine 5.6.

Click the bowl to play its sound. The bowl floats and rotates continuously.

## Features

- Click-to-strike with a configurable cooldown between strikes
- Sine-wave floating animation
- Continuous rotation
- 400x300 windowed display

## Requirements

- Unreal Engine 5.6
- Windows 10/11
- Visual Studio 2022

## Running the packaged build

The packaged executable is at:

```
Saved/StagedBuilds/Windows/CuencoTibetano.exe
```

## Building from source

1. Right-click `CuencoTibetano.uproject` and select **Generate Visual Studio project files**
2. Open `CuencoTibetano.sln` in Visual Studio 2022
3. Build in **Development Editor** configuration
4. Open the project in the Unreal Editor
5. Package via **Platforms > Windows > Package Project**

Or use UAT directly:

```bat
"C:\Program Files\Epic Games\UE_5.6\Engine\Build\BatchFiles\RunUAT.bat" BuildCookRun ^
  -project="%CD%\CuencoTibetano.uproject" ^
  -noP4 -platform=Win64 -clientconfig=Shipping ^
  -cook -build -stage -pak ^
  -stagingdirectory="%CD%\Saved\StagedBuilds"
```

## Project structure

```
Source/CuencoTibetano/
  BowlActor.cpp / .h          — Bowl mesh, audio, float & rotation logic
  CuencoPlayerController.cpp  — Mouse cursor, camera, window size
  CuencoGameMode.cpp          — Game mode setup
Config/
  DefaultEngine.ini           — Engine and resolution defaults
```

## Bowl properties (editable in editor)

| Property | Default | Description |
|---|---|---|
| `BowlSound` | — | Sound asset to play on click |
| `StrikeCooldown` | 0.3 s | Minimum time between strikes |
| `RotationSpeed` | 30 °/s | Yaw rotation speed |
| `FloatSpeed` | 0.5 Hz | Floating oscillation frequency |
| `FloatAmplitude` | 15 cm | Vertical float range |
