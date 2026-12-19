# Runs inside Blender: builds the EARND anatomical mannequin (MakeHuman via MPFB; CC0 output) -> body.blend
# lean athletic male, faceless head, game_engine rig
import bpy, sys, os
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
out = sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
macro = TargetService.get_default_macro_info_dict()
macro.update({"gender": 1.0, "age": 0.45, "muscle": 1.0, "weight": 0.5, "height": 0.6, "proportions": 0.9})
macro["race"] = {"asian": 0.2, "caucasian": 0.5, "african": 0.3}
body = HumanService.create_human(feet_on_ground=True, scale=0.1, macro_detail_dict=macro)
TargetService.reapply_macro_details(body)
extra = {"torso/torso-muscle-pectoral-incr": .55, "torso/torso-muscle-dorsi-incr": .6,
         "arms/l-upperarm-muscle-incr": .55, "arms/r-upperarm-muscle-incr": .55,
         "arms/l-upperarm-shoulder-muscle-incr": .6, "arms/r-upperarm-shoulder-muscle-incr": .6,
         "arms/l-lowerarm-muscle-incr": .4, "arms/r-lowerarm-muscle-incr": .4,
         "legs/l-upperleg-muscle-incr": .45, "legs/r-upperleg-muscle-incr": .45,
         "legs/l-lowerleg-muscle-incr": .5, "legs/r-lowerleg-muscle-incr": .5}
import bl_ext.user_default.mpfb as _m
tdir = os.path.join(os.path.dirname(_m.__file__), "data", "targets")
for k, v in extra.items():
    TargetService.load_target(body, os.path.join(tdir, k + ".target.gz"), weight=v)
rig = HumanService.add_builtin_rig(body, "game_engine")
# faceless: hide the MakeHuman head and put a smooth sculpted mannequin head on the head bone
import mathutils, math
head = body.vertex_groups["head"].index
_mix = body.shape_key_add(name="_mix", from_mix=True); CO = [p.co.copy() for p in _mix.data]; body.shape_key_remove(_mix)
hv = []; hide = []
for v in body.data.vertices:
    w = next((g.weight for g in v.groups if g.group == head), 0)
    if w > 0.97:
        hide.append(v.index); hv.append(body.matrix_world @ CO[v.index])
body.vertex_groups["body"].remove(hide)   # the MPFB mask keeps only the "body" group
mn = mathutils.Vector([min(c[i] for c in hv) for i in range(3)]); mx = mathutils.Vector([max(c[i] for c in hv) for i in range(3)])
print("HEAD", mn, mx)
ctr = (mn + mx) / 2; ctr.y += 0.004; ctr.z = mx.z - (mx.z - mn.z) * 0.53
ax, ay, az = (mx.x - mn.x) / 2 * 0.86, (mx.y - mn.y) / 2 * 0.84, (mx.z - mn.z) / 2 * 0.93
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1, location=(0, 0, 0))
egg = bpy.context.object; egg.name = "Head"
for v in egg.data.vertices:
    x, y, z = v.co
    t = max(0.0, -z)                       # lower half: taper to a jaw and chin
    x *= ax * (1 - 0.22 * t ** 2); y *= ay * (1 - 0.10 * t ** 2); z *= az
    if y < 0 and z < 0: y *= 1 + 0.10 * min(1, -z / az)   # chin slightly forward
    v.co = (x, y, z)
for p in egg.data.polygons: p.use_smooth = True
egg.location = ctr
bpy.context.view_layer.update(); mw = egg.matrix_world.copy()
egg.parent = rig; egg.parent_type = "BONE"; egg.parent_bone = "head"; bpy.context.view_layer.update(); egg.matrix_world = mw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import muscles
muscles.build(body, rig, os.path.splitext(out)[0] + "_muscles.npz")
body.name = "Body"; rig.name = "Rig"
bpy.ops.wm.save_as_mainfile(filepath=out)
print("MODS", [m.name for m in body.modifiers], "HIDDEN", len(hide))
