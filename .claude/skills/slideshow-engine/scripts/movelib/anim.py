# EARND move library: animate the anatomical mannequin on a code-built machine and render a loop.
# Runs inside Blender on body.blend:
#   blender -b body.blend -P anim.py -- <exercise> <out_dir> [--stills] [--accent C6FF3D] [--bg dark|light] [--res 50]
# Everything here is drawn by code: the body (MakeHuman CC0), the IK pose per frame, the machine.
import bpy, sys, os, math
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import muscles

argv = sys.argv[sys.argv.index("--") + 1:]
EX, OUT = argv[0], argv[1]
def opt(k, dflt):
    return argv[argv.index(k) + 1] if k in argv else dflt
STILLS = "--stills" in argv
ACCENT = opt("--accent", "C6FF3D"); BG = opt("--bg", "dark"); RES = int(opt("--res", "100"))
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
body = bpy.data.objects["Body"]; rig = bpy.data.objects["Rig"]; head = bpy.data.objects.get("Head")
FPS = 30; sc.render.fps = FPS
def V(*a): return Vector(a)
def Rx(deg): return Matrix.Rotation(math.radians(deg), 4, "X")
def ease(x): return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, x)))

# ---------------------------------------------------------------- rest measurements
bones = rig.data.bones
def bh(n): return rig.matrix_world @ bones[n].head_local
def bt(n): return rig.matrix_world @ bones[n].tail_local
PELVIS0 = bh("pelvis")
THIGH = (bt("thigh_l") - bh("thigh_l")).length; SHIN = (bt("calf_l") - bh("calf_l")).length
UARM = (bt("upperarm_l") - bh("upperarm_l")).length; FARM = (bt("lowerarm_l") - bh("lowerarm_l")).length
HIP_W = bh("thigh_l").x; SH0 = {s: bh(f"upperarm_{s}") for s in "lr"}
print("LEN thigh %.3f shin %.3f uarm %.3f farm %.3f hipw %.3f" % (THIGH, SHIN, UARM, FARM, HIP_W))

# ---------------------------------------------------------------- controls (IK + empties)
def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.location = loc; e.empty_display_size = .05; return e
CTL = {}
for s in "lr":
    for limb, bone, chain in (("hand", "lowerarm", 2), ("foot", "calf", 2)):
        t = empty(f"{limb}_{s}"); p = empty(f"{limb}pole_{s}")
        c = rig.pose.bones[f"{bone}_{s}"].constraints.new("IK"); c.target = t; c.pole_target = p; c.chain_count = chain
        c.pole_angle = math.radians(-90)
        CTL[f"{limb}_{s}"] = t; CTL[f"{limb}pole_{s}"] = p
# grip: curl the fingers once (they hold a handle in every move here)
def curl(deg, thumb=25):
    for s in "lr":
        for f in ("index", "middle", "ring", "pinky"):
            for k in "123":
                pb = rig.pose.bones[f"{f}_0{k}_{s}"]; pb.rotation_mode = "XYZ"; pb.rotation_euler = (math.radians(deg), 0, 0)
        for k in "23":
            pb = rig.pose.bones[f"thumb_0{k}_{s}"]; pb.rotation_mode = "XYZ"; pb.rotation_euler = (math.radians(thumb), 0, 0)

def place_torso(seat, lean):
    """Put the hip centre at `seat` and tilt the whole torso `lean` degrees about X (+ = forward)."""
    pb = rig.pose.bones["pelvis"]
    rest = bones["pelvis"].matrix_local
    pb.matrix = Matrix.Translation(seat) @ Rx(lean) @ Matrix.Translation(-PELVIS0) @ rest
def torso_pt(p, seat, lean):
    return seat + (Rx(lean) @ (p - PELVIS0).to_4d()).to_3d()

# ---------------------------------------------------------------- machine parts (simple, clean, dark)
MAT = {}
def mat(name, rgb, rough=.4, metal=0.0):
    if name in MAT: return MAT[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = rgb + (1,); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    MAT[name] = m; return m
FRAME = lambda: mat("frame", (0.05, 0.052, 0.056), .35, .7)
PAD = lambda: mat("pad", (0.012, 0.012, 0.013), .55)
CHROME = lambda: mat("chrome", (0.5, 0.5, 0.52), .2, 1.0)
def box(name, ctr, size, m, rot=(0, 0, 0), bevel=.012):
    bpy.ops.mesh.primitive_cube_add(location=ctr); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.rotation_euler = [math.radians(r) for r in rot]
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        bv = o.modifiers.new("b", "BEVEL"); bv.width = bevel; bv.segments = 3
    o.data.materials.append(m); [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o
def cyl(name, a, b, r, m, verts=32):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.name = name
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.data.materials.append(m); [setattr(p, "use_smooth", True) for p in o.data.polygons]
    bv = o.modifiers.new("b", "BEVEL"); bv.width = min(r * .3, .01); bv.segments = 2; bv.limit_method = "ANGLE"; return o
def set_cyl(o, a, b):
    a, b = Vector(a), Vector(b); d = b - a
    o.location = (a + b) / 2; o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.scale = (1, 1, d.length / o.dimensions.z * o.scale.z if o.dimensions.z else 1)
def key(o, f, loc=True, rot=True, scale=False):
    if loc: o.keyframe_insert("location", frame=f)
    if rot: o.keyframe_insert("rotation_quaternion" if o.rotation_mode == "QUATERNION" else "rotation_euler", frame=f)
    if scale: o.keyframe_insert("scale", frame=f)

def palm(s):
    """World position of the palm centre after the pose is evaluated."""
    dg = bpy.context.evaluated_depsgraph_get(); r = rig.evaluated_get(dg)
    w = r.matrix_world @ r.pose.bones[f"hand_{s}"].head; k = r.matrix_world @ r.pose.bones[f"middle_01_{s}"].head
    return w.lerp(k, .75)

# ---------------------------------------------------------------- the exercises
# each returns (frames, glow muscles, camera, per-frame function f(a) that poses + places props)
def seated_leg_curl():
    seat = V(0, 0.06, 0.60); lean = -12
    knee = {s: V(HIP_W * (1 if s == "l" else -1) * .95, seat.y - THIGH * .99, seat.z + .02) for s in "lr"}
    box("seat", (0, .05, seat.z - .13), (.42, .46, .09), PAD())
    bk = torso_pt(V(0, .16, 1.25), seat, lean)
    box("back", (0, bk.y + .02, bk.z - .02), (.40, .08, .70), PAD(), rot=(lean, 0, 0))
    box("base", (0, -.05, .04), (.5, 1.25, .06), FRAME())
    box("post", (0, .32, .45), (.07, .07, .85), FRAME(), bevel=.006)
    box("seatpost", (0, .05, (seat.z - .17) / 2), (.07, .07, seat.z - .17), FRAME(), bevel=.006)
    piv = V(.30, knee["l"].y, knee["l"].z)
    for sx in (1, -1):
        cyl(f"pivot{sx}", (piv.x * sx, piv.y, piv.z), (piv.x * sx + .05 * sx, piv.y, piv.z), .045, FRAME())
        cyl(f"pivpost{sx}", (piv.x * sx + .025 * sx, piv.y, .07), (piv.x * sx + .025 * sx, piv.y, piv.z), .022, FRAME())
        cyl(f"hand{sx}", (.26 * sx, .02, seat.z - .02), (.26 * sx, -.12, seat.z - .02), .016, CHROME())
    tp = knee["l"] + V(0, .15, .095)
    cyl("thighpad", (-.30, tp.y, tp.z), (.30, tp.y, tp.z), .05, PAD())
    for sx in (1, -1):
        cyl(f"tpbar{sx}", (.30 * sx, tp.y, tp.z), (piv.x * sx, piv.y, piv.z), .016, FRAME())
    roller = cyl("roller", (-.27, 0, 0), (.27, 0, 0), .05, PAD())
    arms = [cyl(f"lever{sx}", (0, 0, 0), (0, 0, 1), .018, FRAME()) for sx in (1, -1)]
    for a in arms: a.rotation_mode = "QUATERNION"
    def pose(a, f):
        place_torso(seat, lean)
        beta = 18 + 95 * a                       # shin angle below horizontal
        sv = V(0, -math.cos(math.radians(beta)), -math.sin(math.radians(beta)))
        nv = V(0, math.sin(math.radians(beta)), -math.cos(math.radians(beta)))
        for s, sx in (("l", 1), ("r", -1)):
            k = knee[s]; CTL[f"foot_{s}"].location = k + sv * SHIN
            CTL[f"footpole_{s}"].location = k + V(0, -.2, .6)
            CTL[f"hand_{s}"].location = V(.25 * sx, -.02, seat.z - .02); CTL[f"handpole_{s}"].location = V(.5 * sx, .4, seat.z + .2)
        rc = knee["l"] + sv * SHIN * .86 + nv * .085; rc.x = 0
        roller.location = rc; key(roller, f, rot=False)
        for o, sx in zip(arms, (1, -1)):
            set_cyl(o, (piv.x * sx, piv.y, piv.z), (.27 * sx, rc.y, rc.z)); key(o, f, scale=True)
    return dict(reps=1, down=1.1, hold=.25, up=1.5, top=.35, glow=["hamstrings", "gastroc_medial", "gastroc_lateral"],
                cam=dict(loc=V(2.6, .35, .5), tgt=V(0, -.16, .62), lens=40), pose=pose, grip=55)

def lat_pulldown():
    seat = V(0, .02, .58); lean = -14
    box("seat", (0, .02, seat.z - .13), (.42, .42, .09), PAD())
    box("seatpost", (0, .02, (seat.z - .17) / 2), (.08, .08, seat.z - .17), FRAME(), bevel=.006)
    box("base", (0, -.3, .04), (.7, 1.2, .06), FRAME())
    knee = {s: V(HIP_W * (1 if s == "l" else -1) * 1.05, seat.y - THIGH * .97, seat.z + .03) for s in "lr"}
    tp = knee["l"] + V(0, .16, .12)
    cyl("thighpad", (-.28, tp.y, tp.z), (.28, tp.y, tp.z), .055, PAD())
    box("tower", (0, -.80, 1.25), (.16, .16, 2.45), FRAME(), bevel=.008)
    box("stack", (0, -.80, .55), (.30, .10, .5), mat("plates", (.02, .02, .022), .5, .3))
    box("beam", (0, -.42, 2.42), (.10, .86, .10), FRAME(), bevel=.008)
    box("padpost", (0, (tp.y - .80) / 2, tp.z), (.06, abs(tp.y + .80), .06), FRAME(), bevel=.006)
    pul = V(0, -.08, 2.36)
    cyl("pulley", (-.03, pul.y, pul.z), (.03, pul.y, pul.z), .06, FRAME())
    bar = cyl("bar", (-.62, 0, 0), (.62, 0, 0), .014, CHROME())
    grips = [cyl(f"grip{sx}", (0, 0, 0), (0, 0, 1), .019, PAD()) for sx in (1, -1)]
    cable = cyl("cable", (0, 0, 0), (0, 0, 1), .004, mat("cable", (.01, .01, .01), .5))
    sh = {s: torso_pt(SH0[s], seat, lean) for s in "lr"}
    def pose(a, f):
        lean_a = lean - 4 * a
        place_torso(seat, lean_a)
        shn = {s: torso_pt(SH0[s], seat, lean_a) for s in "lr"}
        top_z = shn["l"].z + (UARM + FARM) * .93; bot_z = shn["l"].z + .02
        hz = top_z + (bot_z - top_z) * a; hy = -.10 + .02 * a
        for s, sx in (("l", 1), ("r", -1)):
            CTL[f"hand_{s}"].location = V(.40 * sx, hy, hz)
            CTL[f"handpole_{s}"].location = V(1.6 * sx, .7, shn[s].z - .5)
            k = knee[s]; CTL[f"foot_{s}"].location = V(k.x * 1.05, k.y + .05, .09); CTL[f"footpole_{s}"].location = k + V(0, -.6, .2)
        bpy.context.view_layer.update()
        pl, pr = palm("l"), palm("r"); c = (pl + pr) / 2
        bar.location = c; key(bar, f, rot=False)
        for o, p in zip(grips, (pl, pr)):
            set_cyl(o, p - V(.06, 0, 0), p + V(.06, 0, 0)); key(o, f, scale=True)
        set_cyl(cable, c, pul); key(cable, f, scale=True)
    return dict(reps=1, down=1.3, hold=.25, up=1.6, top=.3, start_top=True, glow=["lats", "biceps", "rear_delt", "rhomboids"],
                cam=dict(loc=V(1.25, 2.55, 1.45), tgt=V(0, -.05, 1.15), lens=36), pose=pose, grip=70)

def incline_db_press():
    seat = V(0, .05, .56); lean = -58
    box("seat", (0, .0, seat.z - .12), (.34, .40, .08), PAD())
    bc = torso_pt(V(0, .14, 1.30), seat, lean)
    box("back", tuple(bc), (.34, .08, 1.05), PAD(), rot=(lean, 0, 0))
    box("base", (0, .2, .04), (.4, 1.3, .06), FRAME())
    box("post", (0, .05, (seat.z - .16) / 2), (.07, .07, seat.z - .16), FRAME(), bevel=.006)
    rp = torso_pt(V(0, .22, 1.0), seat, lean)
    cyl("strut", (0, rp.y, rp.z), (0, .62, .07), .03, FRAME())
    fwd = (Rx(lean) @ V(0, -1, 0).to_4d()).to_3d().normalized()      # chest normal
    up = (Rx(lean) @ V(0, 0, 1).to_4d()).to_3d().normalized()         # along the torso
    dbs = []
    for sx in (1, -1):
        h = cyl(f"dbh{sx}", (0, 0, 0), (0, 0, 1), .016, CHROME())
        e1 = cyl(f"dbe{sx}a", (0, 0, 0), (0, 0, 1), .055, mat("iron", (.018, .018, .02), .45, .3), verts=6)
        e2 = cyl(f"dbe{sx}b", (0, 0, 0), (0, 0, 1), .055, mat("iron", (.018, .018, .02), .45, .3), verts=6)
        dbs.append((h, e1, e2))
    def pose(a, f):
        place_torso(seat, lean)
        for s, sx in (("l", 1), ("r", -1)):
            sh = torso_pt(SH0[s], seat, lean)
            top = sh + fwd * (UARM + FARM) * .92 - up * .10 + V(-.08 * sx, 0, 0)
            bot = sh + fwd * .13 - up * .16 + V(.13 * sx, 0, 0)
            CTL[f"hand_{s}"].location = top.lerp(bot, a)
            CTL[f"handpole_{s}"].location = sh + V(1.2 * sx, 0, 0) - fwd * .6 - up * .5
            CTL[f"foot_{s}"].location = V(.24 * sx, -.42, .09); CTL[f"footpole_{s}"].location = V(.3 * sx, -.9, .9)
        bpy.context.view_layer.update()
        for (h, e1, e2), s in zip(dbs, "lr"):
            p = palm(s); ax = V(0, 0, 0)
            # dumbbell runs across the palm, roughly along the torso direction (neutral-ish grip turned out)
            dirv = (up * .35 + V(1 if s == "r" else -1, 0, 0) * .94).normalized()
            set_cyl(h, p - dirv * .075, p + dirv * .075); key(h, f, scale=True)
            set_cyl(e1, p - dirv * .155, p - dirv * .075); key(e1, f, scale=True)
            set_cyl(e2, p + dirv * .075, p + dirv * .155); key(e2, f, scale=True)
    return dict(reps=1, down=1.4, hold=.2, up=1.1, top=.3, start_top=True, glow=["upper_chest", "front_delt", "triceps_lateral"],
                cam=dict(loc=V(2.5, -.55, 1.45), tgt=V(0, .2, .95), lens=40), pose=pose, grip=60)

def incline_machine_press():
    """Plate-loaded incline chest press: levers swing on a pivot above/behind the head, so the
    handles travel a real arc (rigid levers), up and slightly in."""
    seat = V(0, .06, .55); lean = -38
    box("seat", (0, .02, seat.z - .12), (.36, .40, .08), PAD())
    bc = torso_pt(V(0, .15, 1.22), seat, lean)
    box("back", tuple(bc), (.38, .08, .86), PAD(), rot=(lean, 0, 0))
    box("base", (0, .45, .035), (1.05, 1.5, .05), FRAME(), bevel=.006)
    box("seatpost", (0, .05, (seat.z - .16) / 2), (.08, .08, seat.z - .16), FRAME(), bevel=.006)
    rp = torso_pt(V(0, .23, .95), seat, lean)
    cyl("strut", (0, rp.y, rp.z), (0, rp.y + .1, .07), .03, FRAME())
    cyl("footbar", (-.32, -.50, .12), (.32, -.50, .12), .02, FRAME())
    box("footbase", (0, -.22, .06), (.07, .62, .05), FRAME(), bevel=.006)
    fwd = (Rx(lean) @ V(0, -1, 0).to_4d()).to_3d().normalized()
    up = (Rx(lean) @ V(0, 0, 1).to_4d()).to_3d().normalized()
    path = {}
    for s, sx in (("l", 1), ("r", -1)):
        sh = torso_pt(SH0[s], seat, lean)
        bot = sh + fwd * .10 - up * .13 + V(.17 * sx, 0, 0)
        pdir = (fwd + up * .42).normalized()               # incline machines press up-and-out, not straight out
        top = sh + pdir * (UARM + FARM) * .985 + V(.03 * sx, 0, 0)
        dvec = (top - bot).normalized()
        n = (up - dvec * up.dot(dvec)).normalized()        # perpendicular to the press line, towards the head
        piv = (bot + top) / 2 + n * 1.0 + V(.16 * sx, 0, 0) # equidistant from both ends -> rigid lever
        path[s] = (piv, bot - piv, top - piv)
    plate_m = mat("iron", (.018, .018, .02), .45, .3)
    parts = {}
    for s, sx in (("l", 1), ("r", -1)):
        piv = path[s][0]
        post_b = V(piv.x + .06 * sx, piv.y + .05, .06)
        cyl(f"post{s}", post_b, (piv.x + .06 * sx, piv.y, piv.z), .04, FRAME())
        cyl(f"axle{s}", (piv.x - .02 * sx, piv.y, piv.z), (piv.x + .10 * sx, piv.y, piv.z), .05, FRAME())
        cyl(f"store{s}", (.50 * sx, .95, .20), (.66 * sx, .95, .20), .025, CHROME())
        cyl(f"storeplate{s}", (.55 * sx, .95, .20), (.59 * sx, .95, .20), .2, plate_m, verts=48)
        parts[s] = dict(lever=cyl(f"lever{s}", (0, 0, 0), (0, 0, 1), .028, FRAME()),
                        grip=cyl(f"grip{s}", (0, 0, 0), (0, 0, 1), .019, PAD()),
                        horn=cyl(f"horn{s}", (0, 0, 0), (0, 0, 1), .024, CHROME()),
                        plate=cyl(f"plate{s}", (0, 0, 0), (0, 0, 1), .2, plate_m, verts=48))
    pa, pb_ = path["l"][0], path["r"][0]
    cyl("crossbar", (pa.x + .06, pa.y, pa.z), (pb_.x - .06, pb_.y, pb_.z), .035, FRAME())
    def pose(a, f):
        place_torso(seat, lean)
        hand = {}
        for s, sx in (("l", 1), ("r", -1)):
            piv, vb, vt = path[s]
            hand[s] = piv + vt.slerp(vb, a)
            sh = torso_pt(SH0[s], seat, lean)
            CTL[f"hand_{s}"].location = hand[s]
            CTL[f"handpole_{s}"].location = sh + V(1.0 * sx, 0, 0) - up * .7 + fwd * .1
            CTL[f"foot_{s}"].location = V(.33 * sx, -.52, .14); CTL[f"footpole_{s}"].location = V(.75 * sx, -1.0, .9)
        bpy.context.view_layer.update()
        for s, sx in (("l", 1), ("r", -1)):
            p = palm(s); piv = path[s][0]; P = parts[s]
            g0, g1 = p - V(.07 * sx, 0, 0), p + V(.07 * sx, 0, 0)
            set_cyl(P["grip"], g0, g1); key(P["grip"], f, scale=True)
            set_cyl(P["lever"], piv, g1); key(P["lever"], f, scale=True)
            hb = g1.lerp(piv, .30); he = hb + V(.26 * sx, 0, 0)
            set_cyl(P["horn"], hb, he); key(P["horn"], f, scale=True)
            set_cyl(P["plate"], hb + V(.12 * sx, 0, 0), hb + V(.165 * sx, 0, 0)); key(P["plate"], f, scale=True)
    return dict(reps=1, down=1.3, hold=.2, up=1.0, top=.35, start_top=True,
                glow=["upper_chest", "mid_chest", "front_delt", "triceps_lateral", "triceps_long"],
                cam=dict(loc=V(1.35, -3.0, 1.85), tgt=V(0, .1, 1.0), lens=40), pose=pose, grip=65)

EXS = {"seated-leg-curl": seated_leg_curl, "lat-pulldown": lat_pulldown, "incline-db-press": incline_db_press,
       "incline-machine-press": incline_machine_press}

# ---------------------------------------------------------------- body material + anatomy
def body_material(glow):
    m = bpy.data.materials.new("Mannequin"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N["Principled BSDF"]
    ao = N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = .06; ao.samples = 16
    ramp = N.new("ShaderNodeValToRGB"); e0, e1 = ramp.color_ramp.elements
    light = BG == "light"
    e0.position = .45; e0.color = (.07, .072, .075, 1) if not light else (.12, .123, .127, 1)
    e1.color = (.24, .245, .25, 1) if not light else (.40, .405, .41, 1)
    L.new(ao.outputs["AO"], ramp.inputs["Fac"])
    bs.inputs["Roughness"].default_value = .42; bs.inputs["Coat Weight"].default_value = .25; bs.inputs["Coat Roughness"].default_value = .3
    hm = m.copy(); hm.name = "HeadMat"
    hb = hm.node_tree.nodes["Principled BSDF"]; hr = [n for n in hm.node_tree.nodes if n.type == "VALTORGB"][0]
    hm.node_tree.links.new(hr.outputs["Color"], hb.inputs["Base Color"])
    im = muscles.paint(glow, os.path.splitext(bpy.data.filepath)[0] + "_muscles.npz")
    acc = tuple((int(ACCENT[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)
    tx = N.new("ShaderNodeTexImage"); tx.image = im; tx.interpolation = "Cubic"
    sep = N.new("ShaderNodeSeparateColor"); L.new(tx.outputs["Color"], sep.inputs["Color"])
    G, D, R = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    fv = N.new("ShaderNodeMapRange"); fv.inputs["To Min"].default_value = .72; L.new(D, fv.inputs["Value"])
    mc = N.new("ShaderNodeMix"); mc.data_type = "RGBA"; mc.blend_type = "MULTIPLY"; mc.inputs["Factor"].default_value = 1
    mc.inputs[6].default_value = acc; L.new(fv.outputs["Result"], mc.inputs[7])
    dk = N.new("ShaderNodeMix"); dk.data_type = "RGBA"; dk.inputs[7].default_value = (acc[0] * .15, acc[1] * .15, acc[2] * .15, 1)
    L.new(mc.outputs[2], dk.inputs[6]); L.new(R, dk.inputs["Factor"])
    gs = N.new("ShaderNodeMapRange"); gs.inputs["From Min"].default_value = .02; gs.inputs["From Max"].default_value = .12; L.new(G, gs.inputs["Value"])
    fin = N.new("ShaderNodeMix"); fin.data_type = "RGBA"; L.new(gs.outputs["Result"], fin.inputs["Factor"])
    L.new(ramp.outputs["Color"], fin.inputs[6]); L.new(dk.outputs[2], fin.inputs[7]); L.new(fin.outputs[2], bs.inputs["Base Color"])
    em = N.new("ShaderNodeMath"); em.operation = "MULTIPLY"; em.inputs[1].default_value = .3 if not light else .05; L.new(gs.outputs["Result"], em.inputs[0])
    L.new(dk.outputs[2], bs.inputs["Emission Color"]); L.new(em.outputs[0], bs.inputs["Emission Strength"])
    body.data.materials.clear(); body.data.materials.append(m)
    sub = body.modifiers.new("sub", "SUBSURF"); sub.levels = 1; sub.render_levels = 2
    if head:
        nb = rig.data.bones["neck_01"]; a0 = rig.matrix_world @ nb.head_local; a1 = head.matrix_world.translation
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=.062, radius2=.05, depth=(a1 - a0).length * 1.02, location=(a0 + a1) / 2)
        plug = bpy.context.object; plug.name = "NeckPlug"
        plug.rotation_mode = "QUATERNION"; plug.rotation_quaternion = (a1 - a0).to_track_quat("Z", "Y")
        [setattr(p, "use_smooth", True) for p in plug.data.polygons]; plug.data.materials.append(hm)
        bpy.context.view_layer.update(); mw = plug.matrix_world.copy()
        plug.parent = rig; plug.parent_type = "BONE"; plug.parent_bone = "neck_01"; bpy.context.view_layer.update(); plug.matrix_world = mw
        head.data.materials.clear(); head.data.materials.append(hm)
        hs = head.modifiers.new("s", "SUBSURF"); hs.render_levels = 1

# ---------------------------------------------------------------- stage, light, camera
def stage(cam_cfg):
    light = BG == "light"
    bgc = (.004, .0045, .005) if not light else (.80, .80, .79)
    w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = bgc + (1,)
    bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object
    fm = bpy.data.materials.new("Floor"); fm.use_nodes = True; fb = fm.node_tree.nodes["Principled BSDF"]
    fb.inputs["Base Color"].default_value = ((.006, .0065, .007) if not light else (.78, .78, .77)) + (1,)
    fb.inputs["Roughness"].default_value = .7; fl.data.materials.append(fm)
    tgt = empty("camtgt", cam_cfg["tgt"])
    def lamp(name, kind, loc, energy, size, color=(1, 1, 1)):
        d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
        if kind == "AREA": d.size = size
        if kind == "SPOT": d.spot_size = math.radians(size); d.spot_blend = .7; d.shadow_soft_size = .5
        o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
        t = o.constraints.new("TRACK_TO"); t.target = tgt; t.track_axis = "TRACK_NEGATIVE_Z"
    k = 1.0 if not light else 1.6
    lamp("key", "AREA", (2.4, -2.4, 3.2), 260 * k, 2.2)
    lamp("rim", "AREA", (-2.4, 2.2, 2.6), 320 * k, 1.6, (.85, .92, 1))
    lamp("fill", "AREA", (-2.6, -2.2, 1.3), 80 * k, 3)
    lamp("top", "SPOT", (0, 0, 5), 110 * k, 40)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = cam_cfg["lens"]; cam.location = cam_cfg["loc"]
    tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"
    sc.render.engine = "BLENDER_EEVEE_NEXT"; sc.eevee.taa_render_samples = int(opt("--samples", "32"))
    sc.eevee.use_shadows = True
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = RES

# ---------------------------------------------------------------- build + animate + render
for o in list(bpy.data.objects):
    if o.type == "MESH" and o not in (body, head): bpy.data.objects.remove(o)
cfg = EXS[EX]()
body_material(cfg["glow"]); stage(cfg["cam"]); curl(cfg.get("grip", 60))
# timeline: [down, hold, up, top] per rep (a = 0 top/start -> 1 end of range)
seg = [(cfg["down"], "d"), (cfg["hold"], "h"), (cfg["up"], "u"), (cfg["top"], "t")]
rep = sum(s for s, _ in seg); total = rep * cfg["reps"]; nf = int(round(total * FPS))
def a_at(t):
    t = t % rep
    for dur, kind in seg:
        if t < dur:
            x = t / dur
            return {"d": ease(x), "h": 1, "u": 1 - ease(x), "t": 0}[kind]
        t -= dur
    return 0
sc.frame_start, sc.frame_end = 1, nf
frames = range(1, nf + 1)
if STILLS: frames = [1, int(cfg["down"] * FPS * .5), int(cfg["down"] * FPS) + 2, int((cfg["down"] + cfg["hold"] + cfg["up"] * .5) * FPS)]
for f in frames:
    sc.frame_set(f)
    a = a_at((f - 1) / FPS)
    cfg["pose"](a, f)
    pb = rig.pose.bones["pelvis"]; pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_quaternion", frame=f)
    for o in CTL.values(): o.keyframe_insert("location", frame=f)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, EX + ".blend"))
if STILLS:
    for i, f in enumerate(frames):
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f"still_{i}.png"); bpy.ops.render.render(write_still=True)
else:
    sc.render.image_settings.file_format = "PNG"; sc.render.filepath = os.path.join(OUT, "f_")
    bpy.ops.render.render(animation=True)
print("DONE", EX, nf, "frames")
