"""
CuencoTibetano – editor setup script.
Run via:  UnrealEditor.exe <uproject> -ExecutePythonScript="setup_content.py"
Creates: FBX import, audio import, gradient background material,
         a simple level with camera + lighting + bowl actor, and saves everything.
"""

import unreal
import os

UPROJECT_DIR   = "D:/UnrealProjects/UE5/CuencoTibetano"
FBX_PATH       = "C:/ProgramData/Epic/EpicGamesLauncher/VaultCache/FabLibrary/Wooden_Bowl-cbc699e1/fbx/high/wooden_bowl_tk5kdiqiw_hi_extracted/Wooden_Bowl_tk5kdiqiw_High.fbx"
TEXTURE_DIR    = "C:/ProgramData/Epic/EpicGamesLauncher/VaultCache/FabLibrary/Wooden_Bowl-cbc699e1/fbx/high/wooden_bowl_tk5kdiqiw_hi_extracted"
MP3_PATH       = "D:/UnrealProjects/UE5/CuencoTibetano/resources/chakra-5-bowl-39233.mp3"

MESH_PKG       = "/Game/Meshes/SM_Bowl"
SOUND_PKG      = "/Game/Audio/SC_BowlStrike"
MAT_BG_PKG     = "/Game/Materials/M_GradientBG"
MAT_BOWL_PKG   = "/Game/Materials/M_Bowl"
MAP_PKG        = "/Game/Maps/MainMap"

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
editor_util  = unreal.EditorUtilityLibrary()
mel          = unreal.MaterialEditingLibrary

# ── helpers ────────────────────────────────────────────────────────────────────

def asset_exists(pkg_path):
    return unreal.EditorAssetLibrary.does_asset_exist(pkg_path)

def make_dirs(content_path):
    unreal.EditorAssetLibrary.make_directory(content_path)

# ── 1. Import FBX mesh ─────────────────────────────────────────────────────────
print("[CT] Importing bowl FBX...")
make_dirs("/Game/Meshes")

if not asset_exists(MESH_PKG):
    opts = unreal.FbxImportUI()
    opts.import_mesh        = True
    opts.import_textures    = False
    opts.import_materials   = False
    opts.import_as_skeletal = False
    opts.static_mesh_import_data.generate_lightmap_u_vs       = True
    opts.static_mesh_import_data.auto_generate_collision       = True
    opts.static_mesh_import_data.combine_meshes                = True

    task = unreal.AssetImportTask()
    task.filename        = FBX_PATH
    task.destination_path = "/Game/Meshes"
    task.destination_name = "SM_Bowl"
    task.replace_existing = True
    task.automated       = True
    task.options         = opts

    asset_tools.import_asset_tasks([task])
    print("[CT] FBX imported.")
else:
    print("[CT] SM_Bowl already exists, skipping.")

bowl_mesh = unreal.load_asset(MESH_PKG)

# ── 2. Import textures ──────────────────────────────────────────────────────────
print("[CT] Importing textures...")
make_dirs("/Game/Textures")

tex_files = {
    "T_Bowl_BaseColor": "Wooden_Bowl_tk5kdiqiw_High_4K_BaseColor.jpg",
    "T_Bowl_Normal":    "Wooden_Bowl_tk5kdiqiw_High_4K_Normal.jpg",
    "T_Bowl_Roughness": "Wooden_Bowl_tk5kdiqiw_High_4K_Roughness.jpg",
    "T_Bowl_AO":        "Wooden_Bowl_tk5kdiqiw_High_4K_AO.jpg",
}

tex_tasks = []
for asset_name, filename in tex_files.items():
    pkg = f"/Game/Textures/{asset_name}"
    if not asset_exists(pkg):
        t = unreal.AssetImportTask()
        t.filename         = os.path.join(TEXTURE_DIR, filename).replace("\\", "/")
        t.destination_path = "/Game/Textures"
        t.destination_name = asset_name
        t.replace_existing = True
        t.automated        = True
        tex_tasks.append(t)

if tex_tasks:
    asset_tools.import_asset_tasks(tex_tasks)
    print(f"[CT] {len(tex_tasks)} texture(s) imported.")

t_base  = unreal.load_asset("/Game/Textures/T_Bowl_BaseColor")
t_norm  = unreal.load_asset("/Game/Textures/T_Bowl_Normal")
t_rough = unreal.load_asset("/Game/Textures/T_Bowl_Roughness")
t_ao    = unreal.load_asset("/Game/Textures/T_Bowl_AO")

# ── 3. Import MP3 audio ─────────────────────────────────────────────────────────
print("[CT] Importing audio...")
make_dirs("/Game/Audio")

SOUND_WAVE_PKG = "/Game/Audio/SW_BowlStrike"
if not asset_exists(SOUND_WAVE_PKG):
    t = unreal.AssetImportTask()
    t.filename         = MP3_PATH
    t.destination_path = "/Game/Audio"
    t.destination_name = "SW_BowlStrike"
    t.replace_existing = True
    t.automated        = True
    asset_tools.import_asset_tasks([t])
    print("[CT] Audio imported.")
else:
    print("[CT] SW_BowlStrike already exists, skipping.")

sound_wave = unreal.load_asset(SOUND_WAVE_PKG)

# Use SoundWave directly as USoundBase (no Cue needed for simple playback)
bowl_sound_asset = sound_wave
print("[CT] Using SoundWave directly as bowl sound.")

# ── 4. Bowl PBR material ────────────────────────────────────────────────────────
print("[CT] Creating bowl material...")
make_dirs("/Game/Materials")

if not asset_exists(MAT_BOWL_PKG):
    m = asset_tools.create_asset("M_Bowl", "/Game/Materials",
                                 unreal.Material, unreal.MaterialFactoryNew())

    def add_tex_sample(mat, tex, x, y):
        node = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, x, y)
        node.set_editor_property("texture", tex)
        return node

    if t_base:
        n = add_tex_sample(m, t_base, -400, 0)
        mel.connect_material_property(n, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)

    if t_norm:
        n = add_tex_sample(m, t_norm, -400, -300)
        n.set_editor_property("sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
        mel.connect_material_property(n, "RGB", unreal.MaterialProperty.MP_NORMAL)

    if t_rough:
        n = add_tex_sample(m, t_rough, -400, -600)
        mel.connect_material_property(n, "R", unreal.MaterialProperty.MP_ROUGHNESS)

    # Metallic constant
    metal_const = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -400, -900)
    metal_const.set_editor_property("r", 0.85)
    mel.connect_material_property(metal_const, "", unreal.MaterialProperty.MP_METALLIC)

    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_asset(MAT_BOWL_PKG)
    print("[CT] M_Bowl created.")

m_bowl = unreal.load_asset(MAT_BOWL_PKG)

# ── 5. Gradient background material ────────────────────────────────────────────
print("[CT] Creating gradient background material...")

if not asset_exists(MAT_BG_PKG):
    m = asset_tools.create_asset("M_GradientBG", "/Game/Materials",
                                 unreal.Material, unreal.MaterialFactoryNew())

    # Unlit, two-sided
    m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    m.set_editor_property("two_sided", True)

    # TexCoord node → use V component for vertical gradient
    tc = mel.create_material_expression(m, unreal.MaterialExpressionTextureCoordinate, -700, 0)

    # Component mask – keep only G (V channel)
    mask = mel.create_material_expression(m, unreal.MaterialExpressionComponentMask, -500, 0)
    mask.set_editor_property("g", True)  # V = green
    mel.connect_material_expressions(tc, "UV", mask, "")

    # Bottom color: deep blue (0.0, 0.25, 0.65)
    col_bot = mel.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -700, -200)
    col_bot.set_editor_property("constant", unreal.LinearColor(r=0.0, g=0.25, b=0.65))

    # Top color: light blue (0.45, 0.75, 1.0)
    col_top = mel.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -700, -400)
    col_top.set_editor_property("constant", unreal.LinearColor(r=0.45, g=0.75, b=1.0))

    # Lerp: A=deep blue, B=light blue, Alpha=V
    lerp = mel.create_material_expression(m, unreal.MaterialExpressionLinearInterpolate, -300, 0)
    mel.connect_material_expressions(col_bot, "", lerp, "A")
    mel.connect_material_expressions(col_top, "", lerp, "B")
    mel.connect_material_expressions(mask,    "", lerp, "Alpha")

    mel.connect_material_property(lerp, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)

    mel.recompile_material(m)
    unreal.EditorAssetLibrary.save_asset(MAT_BG_PKG)
    print("[CT] M_GradientBG created.")

m_bg = unreal.load_asset(MAT_BG_PKG)

# Apply bowl material to mesh
if bowl_mesh and m_bowl:
    bowl_mesh.set_material(0, m_bowl)
    unreal.EditorAssetLibrary.save_asset(MESH_PKG)

# ── 6. Create / open level ─────────────────────────────────────────────────────
print("[CT] Setting up level...")
make_dirs("/Game/Maps")

if asset_exists(MAP_PKG):
    unreal.EditorLevelLibrary.load_level(MAP_PKG)
else:
    unreal.EditorLevelLibrary.new_level(MAP_PKG)

# ── 7. Place bowl actor ─────────────────────────────────────────────────────────
print("[CT] Placing BowlActor...")

bowl_class = unreal.load_class(None, "/Script/CuencoTibetano.BowlActor")
bowl_actor = unreal.EditorLevelLibrary.spawn_actor_from_class(
    bowl_class,
    unreal.Vector(0, 0, 0),
    unreal.Rotator(0, 0, 0)
)

if bowl_actor:
    bowl_actor.set_actor_label("BowlActor")
    if bowl_mesh:
        bowl_actor.bowl_mesh.set_static_mesh(bowl_mesh)
    if bowl_sound_asset:
        bowl_actor.set_editor_property("bowl_sound", bowl_sound_asset)
    bowl_actor.set_actor_scale3d(unreal.Vector(2.0, 2.0, 2.0))
    print("[CT] BowlActor placed.")

# ── 8. Background plane ─────────────────────────────────────────────────────────
print("[CT] Adding gradient background plane...")

bg_actor = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.StaticMeshActor,
    unreal.Vector(800, 0, 0),
    unreal.Rotator(0, 180, 0)
)

if bg_actor:
    bg_actor.set_actor_label("BackgroundPlane")
    plane_mesh = unreal.load_asset("/Engine/BasicShapes/Plane")
    if plane_mesh:
        bg_actor.static_mesh_component.set_static_mesh(plane_mesh)
    if m_bg:
        bg_actor.static_mesh_component.set_material(0, m_bg)
    # Scale to fill the camera view: 2400×1500 units
    bg_actor.set_actor_scale3d(unreal.Vector(240, 150, 1))
    bg_actor.static_mesh_component.set_cast_shadow(False)

# ── 9. Camera ───────────────────────────────────────────────────────────────────
print("[CT] Adding camera...")

cam_actor = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.CameraActor,
    unreal.Vector(-300, 0, 150),
    unreal.Rotator(-20, 0, 0)
)
if cam_actor:
    cam_actor.set_actor_label("MainCamera")
    cam_comp = cam_actor.get_component_by_class(unreal.CameraComponent)
    if cam_comp:
        cam_comp.set_editor_property("field_of_view", 60.0)

# Set as default camera in world settings
world_settings = unreal.GameplayStatics.get_game_mode(level)

# ── 10. Lighting ────────────────────────────────────────────────────────────────
print("[CT] Adding lights...")

dir_light = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.DirectionalLight,
    unreal.Vector(0, 0, 500),
    unreal.Rotator(-45, 30, 0)
)
if dir_light:
    dir_light.set_actor_label("SunLight")
    comp = dir_light.get_component_by_class(unreal.DirectionalLightComponent)
    if comp:
        comp.set_editor_property("intensity", 5.0)

point_light = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.PointLight,
    unreal.Vector(0, 0, 200),
    unreal.Rotator(0, 0, 0)
)
if point_light:
    point_light.set_actor_label("BowlPointLight")
    comp = point_light.get_component_by_class(unreal.PointLightComponent)
    if comp:
        comp.set_editor_property("intensity", 3000.0)
        comp.set_editor_property("light_color", unreal.Color(r=255, g=200, b=130, a=255))

sky_light = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.SkyLight,
    unreal.Vector(0, 0, 500),
    unreal.Rotator(0, 0, 0)
)
if sky_light:
    sky_light.set_actor_label("SkyLight")

# ── 11. World settings – game mode is set via DefaultEngine.ini already ─────────
# The global GameDefaultMap and GlobalDefaultGameMode are configured in DefaultEngine.ini
print("[CT] Game mode configured via DefaultEngine.ini (CuencoGameMode).")

# ── 12. Save level ─────────────────────────────────────────────────────────────
print("[CT] Saving level...")
unreal.EditorLevelLibrary.save_current_level()
unreal.EditorAssetLibrary.save_directory("/Game", recursive=True, only_if_is_dirty=True)

print("[CT] ✓ Setup complete. Open MainMap and press Play.")
