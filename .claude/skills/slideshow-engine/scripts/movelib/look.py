# Runs inside Blender on body.blend: mannequin material + studio light, renders a look still
import bpy, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--")+1:]; out = a[0]; engine = a[1] if len(a) > 1 else "EEVEE"
sc = bpy.context.scene
body = bpy.data.objects["Body"]; rig = bpy.data.objects["Rig"]
for m in list(body.modifiers):
    if m.type == "SUBSURF": body.modifiers.remove(m)
sub = body.modifiers.new("sub", "SUBSURF"); sub.levels = 1; sub.render_levels = 2
# --- anatomical mannequin material: warm ivory, AO in the muscle separations, soft sheen
mat = bpy.data.materials.new("Mannequin"); mat.use_nodes = True; nt = mat.node_tree; N = nt.nodes; L = nt.links
bs = N["Principled BSDF"]
ao = N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 0.06; ao.samples = 16
ramp = N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[0].color = (0.07, 0.072, 0.075, 1)
ramp.color_ramp.elements[1].position = 1.0; ramp.color_ramp.elements[1].color = (0.24, 0.245, 0.25, 1)
L.new(ao.outputs["AO"], ramp.inputs["Fac"]); L.new(ramp.outputs["Color"], bs.inputs["Base Color"])
bs.inputs["Roughness"].default_value = 0.42
hmat = mat.copy(); hmat.name = "HeadMat"
# anatomy layer: lit muscles in the accent colour with fibres and rims
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import muscles
npz = _os.path.splitext(bpy.data.filepath)[0] + "_muscles.npz"
im = muscles.paint(a[2].split(",") if len(a) > 2 else ["quads", "hamstrings", "chest", "lats", "biceps", "front_delt", "calves", "glutes", "abs"], npz)
acc = tuple(int((a[3] if len(a) > 3 else "C6FF3D")[i:i+2], 16) / 255 for i in (0, 2, 4))
acc = tuple(c ** 2.2 for c in acc) + (1,)
tx = N.new("ShaderNodeTexImage"); tx.image = im; tx.interpolation = "Cubic"
sep = N.new("ShaderNodeSeparateColor"); L.new(tx.outputs["Color"], sep.inputs["Color"])
G, D, R = sep.outputs[0], sep.outputs[1], sep.outputs[2]
fibv = N.new("ShaderNodeMapRange"); fibv.inputs["To Min"].default_value = 0.72; fibv.inputs["To Max"].default_value = 1.0; L.new(D, fibv.inputs["Value"])
mcol = N.new("ShaderNodeMix"); mcol.data_type = "RGBA"; mcol.blend_type = "MULTIPLY"; mcol.inputs["Factor"].default_value = 1
mcol.inputs[6].default_value = acc; L.new(fibv.outputs["Result"], mcol.inputs[7])
dark = N.new("ShaderNodeMix"); dark.data_type = "RGBA"; dark.inputs[7].default_value = (acc[0]*.15, acc[1]*.15, acc[2]*.15, 1)
L.new(mcol.outputs[2], dark.inputs[6]); L.new(R, dark.inputs["Factor"])
gsm = N.new("ShaderNodeMapRange"); gsm.inputs["From Min"].default_value = 0.02; gsm.inputs["From Max"].default_value = 0.12; L.new(G, gsm.inputs["Value"])
fin = N.new("ShaderNodeMix"); fin.data_type = "RGBA"; L.new(gsm.outputs["Result"], fin.inputs["Factor"])
L.new(ramp.outputs["Color"], fin.inputs[6]); L.new(dark.outputs[2], fin.inputs[7]); L.new(fin.outputs[2], bs.inputs["Base Color"])
em = N.new("ShaderNodeMath"); em.operation = "MULTIPLY"; em.inputs[1].default_value = 0.3; L.new(gsm.outputs["Result"], em.inputs[0])
L.new(dark.outputs[2], bs.inputs["Emission Color"]); L.new(em.outputs[0], bs.inputs["Emission Strength"])
body.data.materials.clear(); body.data.materials.append(mat)
hd = bpy.data.objects.get("Head")
if hd:
    hd.data.materials.clear(); hd.data.materials.append(hmat)
if hd: hm = hd.modifiers.new("s","SUBSURF"); hm.render_levels = 1
for o in list(bpy.data.objects):
    if o.type == "MESH" and o not in (body,) and o.name != "Head": bpy.data.objects.remove(o)
# --- stage
bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object
fm = bpy.data.materials.new("Floor"); fm.use_nodes = True; fb = fm.node_tree.nodes["Principled BSDF"]
fb.inputs["Base Color"].default_value = (0.004, 0.0045, 0.005, 1); fb.inputs["Roughness"].default_value = 0.6; fl.data.materials.append(fm)
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.006, 0.0065, 0.007, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1
def light(name, kind, loc, energy, size, color=(1,1,1)):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    if kind == "AREA": d.size = size
    if kind == "SPOT": d.spot_size = math.radians(size); d.spot_blend = 0.6; d.shadow_soft_size = 0.4
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
    t = o.constraints.new("TRACK_TO"); t.target = body; t.track_axis = "TRACK_NEGATIVE_Z"; return o
light("key", "AREA", (2.2, -2.6, 3.2), 260, 2.0)
light("rim", "AREA", (-2.4, 2.0, 2.6), 300, 1.5, (0.85, 0.92, 1.0))
light("fill", "AREA", (-2.6, -2.2, 1.2), 70, 3.0)
light("top", "SPOT", (0, -0.3, 5.0), 120, 38)
# --- camera
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 50
tgt = bpy.data.objects.new("T", None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 0.92)
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = 50
if engine == "CYCLES":
    sc.render.engine = "CYCLES"; sc.cycles.samples = 48; sc.cycles.use_denoising = True
else:
    sc.render.engine = "BLENDER_EEVEE_NEXT"; sc.eevee.taa_render_samples = 32
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
for i, (ang, nm, r, tz) in enumerate([(0, "front", 4.4, .92), (35, "34", 4.4, .92), (150, "back", 4.4, .92), (20, "face", 1.1, 1.62)]):
    tgt.location.z = tz; cam.location = (r*math.sin(math.radians(ang)), -r*math.cos(math.radians(ang)), tz + 0.15)
    sc.render.filepath = f"{out}_{nm}.png"; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=out + ".blend")
