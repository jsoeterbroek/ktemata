"""Blender side of the renders, started by blender_run.py with a JSON job after "--".

The job is {"shots": [...], "result": path}. A shot has a "size", "camera", optional "background"
(transparent without one), "objects" [{"stl", "color", "matrices"}] and "frames": the output paths,
one per matrix. STL units are mm; the scene is built in decimetres so light and shadow
defaults behave.
"""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

SCALE = 0.01


def linear(hex_color):
    v = [int(hex_color.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in v]


def add_object(spec):
    bpy.ops.wm.stl_import(filepath=spec["stl"])
    ob = bpy.context.object
    ob.data.transform(Matrix.Scale(SCALE, 4))  # in the mesh: matrix_world is replaced per frame
    ob.data.shade_smooth()
    ob.data.set_sharp_from_angle(angle=math.radians(30))
    mat = bpy.data.materials.new(ob.name)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*linear(spec["color"]), 1)
    bsdf.inputs["Roughness"].default_value = 0.55
    bsdf.inputs["Specular IOR Level"].default_value = 0.2     # matt print, true to the palette
    ob.data.materials.append(mat)
    return ob


def scaled(rows):
    m = Matrix(rows)
    m.translation *= SCALE
    return m


def add_sun(rotation, strength, angle):
    data = bpy.data.lights.new("sun", "SUN")
    data.energy, data.angle = strength, math.radians(angle)
    ob = bpy.data.objects.new("sun", data)
    bpy.context.collection.objects.link(ob)
    return ob, Matrix.Rotation(math.radians(rotation[1]), 4, "Z") @ Matrix.Rotation(
        math.radians(rotation[0]), 4, "X")


def set_camera(scene, cam, objects):
    """Gimbal camera: "target", "tilt", "turn" and "distance"; no distance fits the objects."""
    data = bpy.data.cameras.new("camera")
    data.sensor_fit = "VERTICAL"
    data.angle = math.radians(cam.get("fov", 22.5))
    data.clip_end = 1000
    ob = bpy.data.objects.new("camera", data)
    bpy.context.collection.objects.link(ob)
    scene.camera = ob
    turn = Matrix.Rotation(math.radians(cam["turn"]), 4, "Z")
    rot = turn @ Matrix.Rotation(math.radians(cam["tilt"]), 4, "X")
    target = Vector(cam.get("target", (0, 0, 0))) * SCALE
    if "distance" in cam:
        ob.matrix_world = Matrix.Translation(target) @ rot @ Matrix.Translation(
            (0, 0, cam["distance"] * SCALE))
    else:
        ob.matrix_world = rot
        bpy.context.view_layer.update()
        coords = [c for o in objects for v in o.data.vertices for c in o.matrix_world @ v.co]
        pos, _ = ob.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), coords)
        back = rot @ Vector((0, 0, 1))
        centre = sum((o.matrix_world @ Vector(c) for o in objects for c in o.bound_box),
                     Vector()) / (8 * len(objects))
        ob.matrix_world = Matrix.Translation(pos + back * (pos - centre).length * 0.08) @ rot
    # Lights hang off the camera, so every view is lit from the same side.
    for spec in (((-35, -45), 2.0, 8), ((-20, 60), 0.7, 30)):
        light, aim = add_sun(*spec)
        light.matrix_world = turn @ Matrix.Rotation(math.radians(cam["tilt"] * 0.5), 4, "X") @ aim


def render(shot):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 32
    scene.eevee.use_raytracing = True          # contact shading in the pockets
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x, scene.render.resolution_y = shot["size"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB" if shot.get("background") else "RGBA"
    scene.render.film_transparent = not shot.get("background")

    world = bpy.data.worlds.new("world")
    world.use_nodes = True
    scene.world = world
    nodes, links = world.node_tree.nodes, world.node_tree.links
    nodes.clear()
    fill = nodes.new("ShaderNodeBackground")
    fill.inputs["Color"].default_value = (1, 1, 1, 1)
    fill.inputs["Strength"].default_value = 0.35
    out = nodes.new("ShaderNodeOutputWorld")
    surface = fill.outputs[0]
    if shot.get("background"):                 # the camera sees the colour, the parts see the fill
        seen, mix = nodes.new("ShaderNodeBackground"), nodes.new("ShaderNodeMixShader")
        seen.inputs["Color"].default_value = (*linear(shot["background"]), 1)
        links.new(nodes.new("ShaderNodeLightPath").outputs["Is Camera Ray"], mix.inputs[0])
        links.new(surface, mix.inputs[1])
        links.new(seen.outputs[0], mix.inputs[2])
        surface = mix.outputs[0]
    links.new(surface, out.inputs["Surface"])

    objects = [add_object(o) for o in shot["objects"]]
    for i, path in enumerate(shot["frames"]):
        for ob, spec in zip(objects, shot["objects"]):
            ob.matrix_world = scaled(spec["matrices"][i])
        bpy.context.view_layer.update()
        if i == 0:
            set_camera(scene, shot["camera"], objects)
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)


job = json.loads(Path(sys.argv[sys.argv.index("--") + 1]).read_text())
for s in job["shots"]:
    render(s)
Path(job["result"]).write_text("ok")
