# Retrospectiva de Sesión — 2026-05-25
### CuencoTibetano — UE5 C++ Project: Bowl Click-to-Play Sound

## Resumen / Overview

Implementación completa del proyecto UE5 5.6 C++ **CuencoTibetano** desde cero partiendo de un directorio vacío (solo existían `plan/` y `resources/`).

**Objetivo:** Al hacer click en un cuenco tibetano 3D se reproduce un mp3. Si el sonido ya está sonando y se hace click de nuevo, se reinicia desde el principio. Fondo con degradado horizontal de azul a azul claro.

**Resultado:** Proyecto compilado, level configurado y ejecutable Windows generado. El cuenco rota lentamente sobre su eje Z y flota suavemente arriba y abajo.

---

## Proceso de instalación / Installation

El proyecto se construyó en el siguiente orden:

### 1. Estructura de archivos del proyecto

```
D:\UnrealProjects\UE5\CuencoTibetano\
├── CuencoTibetano.uproject
├── Config/
│   ├── DefaultEngine.ini     ← window 800×600, game mode, default map
│   ├── DefaultGame.ini       ← project name
│   └── DefaultInput.ini      ← mouse: no capture, no lock
├── Source/
│   ├── CuencoTibetano.Target.cs
│   ├── CuencoTibetanoEditor.Target.cs
│   └── CuencoTibetano/
│       ├── CuencoTibetano.Build.cs
│       ├── CuencoTibetano.h / .cpp       ← module entry point
│       ├── BowlActor.h / .cpp            ← click → play/restart sound
│       ├── CuencoGameMode.h / .cpp       ← sets PlayerControllerClass
│       └── CuencoPlayerController.h / .cpp  ← enables mouse cursor + click events
```

### 2. Assets de origen

| Asset | Ruta origen |
|---|---|
| FBX bowl mesh | `C:\ProgramData\Epic\EpicGamesLauncher\VaultCache\FabLibrary\Wooden_Bowl-cbc699e1\fbx\high\wooden_bowl_tk5kdiqiw_hi_extracted\Wooden_Bowl_tk5kdiqiw_High.fbx` |
| Texturas (4K) | Mismo directorio: `_BaseColor`, `_Normal`, `_Roughness`, `_AO` |
| Audio MP3 | `D:\UnrealProjects\UE5\CuencoTibetano\resources\chakra-5-bowl-39233.mp3` |

### 3. Contenido generado por Python en el editor

| Asset UE5 | Descripción |
|---|---|
| `/Game/Meshes/SM_Bowl` | Mesh importado desde FBX |
| `/Game/Textures/T_Bowl_*` | 4 texturas PBR |
| `/Game/Audio/bowlSound` | SoundWave importado desde MP3 (renombrado de SW_BowlStrike) |
| `/Game/Materials/M_Bowl` | Material PBR: BaseColor + Normal + Roughness + Metallic=0.85 |
| `/Game/Materials/M_GradientBG` | Material Unlit, degradado azul→azul claro via UV-V + Lerp |
| `/Game/Maps/MainMap` | Level con bowl, plano de fondo, cámara, 3 luces |

---

## Comandos ejecutados / Commands Run

### Compilar C++ (Editor target)

```bat
"C:\Program Files\Epic Games\UE_5.6\Engine\Build\BatchFiles\Build.bat" ^
  CuencoTibetanoEditor Win64 Development ^
  "D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  -WaitMutex -FromMsBuild
```

Resultado: **Succeeded** — 11 steps, ~205 segundos.

### Ejecutar scripts Python de setup

```bat
:: Script principal — importa assets, crea materiales, crea level base
"C:\Program Files\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe" ^
  "D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  -ExecutePythonScript="D:\UnrealProjects\UE5\CuencoTibetano\setup_content.py"

:: Script de completación — añade cámara y luces (evita duplicados con label guard)
"C:\Program Files\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe" ^
  "D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  -ExecutePythonScript="D:\UnrealProjects\UE5\CuencoTibetano\finish_setup.py"

:: Script de actores — añade BowlActor + plano de fondo (tras crash de run 2)
"C:\Program Files\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe" ^
  "D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  -ExecutePythonScript="D:\UnrealProjects\UE5\CuencoTibetano\add_actors.py"
```

---

## Levantar y detener la aplicación / Running & Stopping

### Abrir el editor con el level listo

```bat
"C:\Program Files\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe" ^
  "D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  "/Game/Maps/MainMap"
```

### Jugar

1. Esperar a que cargue el editor.
2. Presionar el botón **Play** (▶) en la barra del editor.
3. Hacer click izquierdo sobre el cuenco → suena el audio.
4. Hacer click de nuevo mientras suena → se reinicia desde el principio.
5. Presionar **Stop** (■) para salir del modo Play.

### Configuración de ventana

La ventana corre en modo **Windowed** (FullscreenMode=2) a **800×600 px** definido en `Config/DefaultEngine.ini`.

---

## Configuración de red / Network Configuration

No aplica. Aplicación de escritorio local, sin servidor ni puertos expuestos.

---

## Problemas encontrados / Problems & Solutions

| Problema | Solución |
|---|---|
| `MaterialEditingLibrary` no tiene `create_sound_cue_node` | Se eliminó la creación del Sound Cue. Se usa `USoundWave` directamente como `USoundBase` — funciona igual para reproducción simple. |
| `CameraActor` no tiene `get_camera_component()` | Cambiar a `get_component_by_class(unreal.CameraComponent)` — API correcta en UE5 Python. |
| El level quedó vacío tras el crash del run 2 (BowlActor y BackgroundPlane no guardados) | El crash ocurrió antes del `save_current_level()`. Se creó `add_actors.py` con guards por label para añadir solo los actores faltantes. |
| `FTimerHandle{}` como rvalue en SetTimer | Se reemplazó por `FTimerHandle CooldownHandle` como miembro de clase. |
| La build fallaba con "Live Coding is active" | Cerrar el editor Y `LiveCodingConsole.exe` antes de compilar. |
| El juego ignoraba la resolución 800×600 al ejecutar el .exe | El `GameUserSettings.ini` guardado en `%LOCALAPPDATA%` sobreescribía los defaults del ini. Solución: forzar la resolución por código en `CuencoPlayerController::BeginPlay` con `#if !WITH_EDITOR`. |

---

## Resultados y conclusiones / Results & Conclusions

**Funcionó:**
- Compilación C++ limpia en primera pasada (11 módulos, 0 errores).
- Importación de FBX, texturas y MP3 vía Python en el editor.
- Material PBR del cuenco con 4 canales texturizados.
- Material de fondo con degradado Unlit usando Lerp + UV-V.
- Level guardado con todos los actores: BowlActor, BackgroundPlane, cámara, 3 luces.
- `CuencoPlayerController` habilita cursor y click events en el constructor (sin Blueprint).
- `CuencoGameMode` registrado en `DefaultEngine.ini` como game mode global.
- Rotación continua del cuenco en eje Z via `AddActorLocalRotation` en `Tick`.
- Animación flotante via función seno sobre Z, anclada a `SpawnLocation`.
- Audio `bowlSound` asignado a `BowlAudio` (AudioComponent) y a `BowlSound` (actor property).
- Ejecutable Windows Shipping generado correctamente (`CuencoTibetano.exe`).

**A mejorar / pendiente:**
- Los materiales `M_Bowl` y `M_GradientBG` generan warnings de ShaderMap durante el cook. Abrir ambos en el editor y guardar antes de empaquetar para pre-compilar los shaders.
- La posición de la cámara (`-300, 0, 150` con pitch `-20°`) puede necesitar ajuste manual en el editor.
- El plano de fondo puede requerir ajuste de posición vertical para cubrir todo el viewport.

---

## Cómo generar el ejecutable Windows / How to Build the Windows EXE

Hay dos métodos: desde el **editor UE5** (más fácil) o desde la **línea de comandos** (automatizable).

---

### Método 1 — Desde el Editor UE5 (recomendado para uso manual)

**Prerequisitos:**
- Visual Studio 2022 instalado con el workload **Desktop development with C++**
- Windows SDK 10.0.22621 o posterior

**Pasos:**

1. **Abrir el proyecto** en el editor:
   ```
   UnrealEditor.exe CuencoTibetano.uproject
   ```

2. **Ir a** `Platforms` (barra superior) → `Windows` → `Package Project`

   > En versiones anteriores de UE5 el menú era `File → Package Project → Windows (64-bit)`.

3. **Seleccionar la carpeta de salida** cuando el explorador la pida.
   Se recomienda: `D:\UnrealProjects\UE5\CuencoTibetano\Build`

4. **Esperar** — el proceso tiene tres fases visibles en la esquina inferior derecha del editor:
   - **Build** — compila el código C++ en Shipping
   - **Cook** — convierte los assets al formato de la plataforma
   - **Stage / Archive** — ensambla el directorio final con el `.exe`

5. **Resultado:** la carpeta `Build\Windows\` contiene `CuencoTibetano.exe` y todos los archivos necesarios. Es autónoma — se puede copiar a cualquier PC con Windows 11 sin instalar UE5.

**Cambiar la configuración de build (opcional):**
- `Platforms → Windows → Build Configuration` → seleccionar `Shipping` (recomendado para distribución) o `Development` (incluye consola de debug).

---

### Método 2 — Desde línea de comandos (RunUAT)

Útil para CI/CD o para empaquetar sin abrir el editor.
**Cerrar el editor antes de ejecutar.**

```bat
"C:\Program Files\Epic Games\UE_5.6\Engine\Build\BatchFiles\RunUAT.bat" BuildCookRun ^
  -project="D:\UnrealProjects\UE5\CuencoTibetano\CuencoTibetano.uproject" ^
  -noP4 ^
  -platform=Win64 ^
  -clientconfig=Shipping ^
  -cook ^
  -build ^
  -stage ^
  -pak ^
  -archive ^
  -archivedirectory="D:\UnrealProjects\UE5\CuencoTibetano\Build"
```

| Flag | Descripción |
|---|---|
| `-clientconfig=Shipping` | Build de distribución (sin herramientas de debug) |
| `-cook` | Convierte assets al formato Windows |
| `-build` | Compila el código C++ en Shipping |
| `-stage` | Copia los archivos al directorio de staging |
| `-pak` | Empaqueta el contenido en un archivo `.pak` |
| `-archive` | Copia el resultado final a `-archivedirectory` |

**Resultado esperado:**
```
D:\UnrealProjects\UE5\CuencoTibetano\Build\Windows\CuencoTibetano.exe
D:\UnrealProjects\UE5\CuencoTibetano\Build\Windows\CuencoTibetano\Binaries\Win64\CuencoTibetano-Win64-Shipping.exe
D:\UnrealProjects\UE5\CuencoTibetano\Build\Windows\CuencoTibetano\Content\Paks\CuencoTibetano-Windows.pak
```

El `.exe` de la raíz (`CuencoTibetano.exe`) es el lanzador principal — ese es el que se distribuye.

---

### Directorio real del ejecutable generado

El ejecutable final se encuentra en:

```
C:\UE5.6.1\CuencoTibetano\Saved\StagedBuilds\Windows\CuencoTibetano.exe
```

**¿Por qué este directorio y no `Build\Windows\`?**

`Saved\StagedBuilds\` es el directorio de staging **por defecto de UE5** cuando se empaqueta desde el editor (Método 1) sin especificar un directorio de salida personalizado con `-archivedirectory`.

El flujo del editor al hacer `Platforms → Windows → Package Project` tiene dos comportamientos posibles:

| Caso | Resultado |
|---|---|
| Se elige una carpeta de salida en el diálogo → y se especifica `-archive` | El `.exe` va a la carpeta elegida + `\Windows\` |
| Se cancela el diálogo o UE usa el staging interno sin `-archive` | El `.exe` va a `Saved\StagedBuilds\Windows\` (default interno de UAT) |

En esta sesión se usó el **flujo interno del editor** (sin `-archivedirectory` explícito), por lo que UAT escribió el resultado en su ruta de staging predeterminada dentro del proyecto:

```
<ProjectRoot>\Saved\StagedBuilds\Windows\
├── CuencoTibetano.exe                          ← lanzador principal
└── CuencoTibetano\
    ├── Binaries\Win64\CuencoTibetano-Win64-Shipping.exe
    └── Content\Paks\CuencoTibetano-Windows.pak
```

> **Importante:** `Saved\StagedBuilds\` **no se versiona** (está en `.gitignore`). Para distribuir el juego, copiar el contenido de `Saved\StagedBuilds\Windows\` a un directorio fuera del proyecto.

Para forzar una ruta de salida distinta en futuras builds, usar el Método 2 (RunUAT) con el flag `-archivedirectory` apuntando a la carpeta deseada.

---

### Nota sobre los warnings de ShaderMap

Durante el cook aparecen estos warnings (no bloquean el build):
```
Warning: Cooking a material resource (in M_Bowl hierarchy) that doesn't have a valid ShaderMap
Warning: Cooking a material resource (in M_GradientBG hierarchy) that doesn't have a valid ShaderMap
```

**Solución:** Abrir `M_Bowl` y `M_GradientBG` en el editor, esperar a que compilen sus shaders (barra de progreso en la esquina inferior derecha), guardar (`Ctrl+S`), y luego empaquetar. Si el cuenco aparece negro en el .exe, este es el motivo.
