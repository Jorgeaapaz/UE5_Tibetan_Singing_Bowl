"""
CuencoTibetano – finish setup script.
Runs after setup_content.py partially succeeded.
Loads MainMap, adds missing camera + lights, saves.
"""

import unreal

MAP_PKG = "/Game/Maps/MainMap"

print("[CT] Loading MainMap...")
unreal.EditorLevelLibrary.load_level(MAP_PKG)

world = unreal.EditorLevelLibrary.get_editor_world()

# Check existing actors by label to avoid duplicates
existing_labels = {a.get_actor_label() for a in unreal.EditorLevelLibrary.get_all_level_actors()}
print(f"[CT] Existing actors: {existing_labels}")

# ── Camera ──────────────────────────────────────────────────────────────────────
if "MainCamera" not in existing_labels:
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
        print("[CT] Camera added.")
else:
    print("[CT] Camera already exists.")

# ── Directional light ────────────────────────────────────────────────────────────
if "SunLight" not in existing_labels:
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
        print("[CT] Directional light added.")
else:
    print("[CT] SunLight already exists.")

# ── Point light ──────────────────────────────────────────────────────────────────
if "BowlPointLight" not in existing_labels:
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
        print("[CT] Point light added.")
else:
    print("[CT] BowlPointLight already exists.")

# ── Sky light ────────────────────────────────────────────────────────────────────
if "SkyLight" not in existing_labels:
    sky_light = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.SkyLight,
        unreal.Vector(0, 0, 500),
        unreal.Rotator(0, 0, 0)
    )
    if sky_light:
        sky_light.set_actor_label("SkyLight")
        print("[CT] Sky light added.")
else:
    print("[CT] SkyLight already exists.")

# ── Save ─────────────────────────────────────────────────────────────────────────
print("[CT] Saving level...")
unreal.EditorLevelLibrary.save_current_level()
print("[CT] ✓ Setup complete. Press Play in the editor.")
