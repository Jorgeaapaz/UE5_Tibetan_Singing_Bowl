"""
CuencoTibetano – add BowlActor and background plane to MainMap.
"""

import unreal

MAP_PKG = "/Game/Maps/MainMap"

print("[CT] Loading MainMap...")
unreal.EditorLevelLibrary.load_level(MAP_PKG)

existing_labels = {a.get_actor_label() for a in unreal.EditorLevelLibrary.get_all_level_actors()}
print(f"[CT] Existing actors: {existing_labels}")

# ── Bowl actor ───────────────────────────────────────────────────────────────────
if "BowlActor" not in existing_labels:
    bowl_class = unreal.load_class(None, "/Script/CuencoTibetano.BowlActor")
    if bowl_class:
        bowl_actor = unreal.EditorLevelLibrary.spawn_actor_from_class(
            bowl_class,
            unreal.Vector(0, 0, 0),
            unreal.Rotator(0, 0, 0)
        )
        if bowl_actor:
            bowl_actor.set_actor_label("BowlActor")

            bowl_mesh = unreal.load_asset("/Game/Meshes/SM_Bowl")
            if bowl_mesh:
                bowl_actor.bowl_mesh.set_static_mesh(bowl_mesh)

            sound_wave = unreal.load_asset("/Game/Audio/SW_BowlStrike")
            if sound_wave:
                bowl_actor.set_editor_property("bowl_sound", sound_wave)

            bowl_actor.set_actor_scale3d(unreal.Vector(2.0, 2.0, 2.0))
            print("[CT] BowlActor placed.")
    else:
        print("[CT] ERROR: Could not load BowlActor class.")
else:
    print("[CT] BowlActor already exists.")

# ── Background plane ─────────────────────────────────────────────────────────────
if "BackgroundPlane" not in existing_labels:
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
        m_bg = unreal.load_asset("/Game/Materials/M_GradientBG")
        if m_bg:
            bg_actor.static_mesh_component.set_material(0, m_bg)
        bg_actor.set_actor_scale3d(unreal.Vector(240, 150, 1))
        bg_actor.static_mesh_component.set_cast_shadow(False)
        print("[CT] BackgroundPlane placed.")
else:
    print("[CT] BackgroundPlane already exists.")

# ── Save ─────────────────────────────────────────────────────────────────────────
print("[CT] Saving...")
unreal.EditorLevelLibrary.save_current_level()
print("[CT] ✓ All actors saved.")
