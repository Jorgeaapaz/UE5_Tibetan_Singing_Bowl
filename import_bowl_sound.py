"""
Import chakra-5-bowl-39233.mp3 as /Game/Audio/bowlSound
and assign it to the BowlActor's BowlAudio Sound property in MainMap.
"""

import unreal

MP3_PATH      = "D:/UnrealProjects/UE5/CuencoTibetano/resources/chakra-5-bowl-39233.mp3"
SOUND_PKG     = "/Game/Audio/bowlSound"
MAP_PKG       = "/Game/Maps/MainMap"

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

# ── 1. Import MP3 as bowlSound ──────────────────────────────────────────────────
if not unreal.EditorAssetLibrary.does_asset_exist(SOUND_PKG):
    task = unreal.AssetImportTask()
    task.filename         = MP3_PATH
    task.destination_path = "/Game/Audio"
    task.destination_name = "bowlSound"
    task.replace_existing = True
    task.automated        = True
    asset_tools.import_asset_tasks([task])
    print("[CT] bowlSound imported.")
else:
    print("[CT] bowlSound already exists.")

sound_wave = unreal.load_asset(SOUND_PKG)
if not sound_wave:
    print("[CT] ERROR: could not load bowlSound asset.")
    raise SystemExit(1)

print(f"[CT] Loaded: {sound_wave.get_path_name()}")

# ── 2. Load level and find BowlActor ───────────────────────────────────────────
unreal.EditorLevelLibrary.load_level(MAP_PKG)

bowl_actor = None
for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    if actor.get_actor_label() == "BowlActor":
        bowl_actor = actor
        break

if not bowl_actor:
    print("[CT] ERROR: BowlActor not found in level.")
    raise SystemExit(1)

print(f"[CT] Found BowlActor: {bowl_actor}")

# ── 3. Assign sound to BowlAudio component (Sound property) ───────────────────
bowl_audio = bowl_actor.get_component_by_class(unreal.AudioComponent)
if bowl_audio:
    bowl_audio.set_editor_property("sound", sound_wave)
    print("[CT] BowlAudio.Sound assigned.")
else:
    print("[CT] WARNING: AudioComponent not found on BowlActor.")

# Also set the actor-level BowlSound property (used in BeginPlay)
bowl_actor.set_editor_property("bowl_sound", sound_wave)
print("[CT] BowlActor.BowlSound assigned.")

# ── 4. Save ─────────────────────────────────────────────────────────────────────
unreal.EditorLevelLibrary.save_current_level()
unreal.EditorAssetLibrary.save_asset(SOUND_PKG)
print("[CT] ✓ bowlSound imported and assigned.")
