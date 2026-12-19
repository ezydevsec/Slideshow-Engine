# Muscle map for the EARND anatomical mannequin (runs inside Blender, uses numpy).
# Each muscle = a centreline on the body surface (from the rig's bones + a facing direction) and a
# half-width. build() rasterises the body's UV layout at RES x RES, gives every texel its rest-pose
# 3D position, and writes per-muscle weight + fibre-stripe masks to muscles.npz.
# paint() combines the muscles a clip lights up into one RGBA texture: R glow, G fibre detail, B rim.
import bpy, math, os
import numpy as np
from mathutils import Vector

RES = 2048
F, B_, IN = Vector((0, -1, 0)), Vector((0, 1, 0)), Vector((-1, 0, 0))
def d(*v): return Vector(v).normalized()
Z = (0, 0, 0)

# name: ([(bone, t along bone, facing dir for the LEFT side, offset xyz from the axis point)], half-width m)
MUSCLES = {
    "rectus_femoris":  ([("thigh", .1, F, Z), ("thigh", .5, F, Z), ("thigh", .86, F, Z)], .034),
    "vastus_lateralis": ([("thigh", .2, d(.85, -.5, 0), Z), ("thigh", .55, d(.8, -.6, 0), Z), ("thigh", .9, d(.55, -.85, 0), Z)], .04),
    "vastus_medialis": ([("thigh", .5, d(-.6, -.8, 0), Z), ("thigh", .75, d(-.7, -.7, 0), Z), ("thigh", .93, d(-.5, -.85, 0), Z)], .034),
    "biceps_femoris":  ([("thigh", .15, d(.45, .9, 0), Z), ("thigh", .5, d(.45, .9, 0), Z), ("thigh", .92, d(.65, .76, 0), Z)], .034),
    "semitendinosus":  ([("thigh", .15, d(-.35, .94, 0), Z), ("thigh", .5, d(-.4, .92, 0), Z), ("thigh", .92, d(-.65, .76, 0), Z)], .034),
    "adductors":       ([("thigh", .08, IN, Z), ("thigh", .3, IN, Z), ("thigh", .55, d(-.9, .2, 0), Z)], .045),
    "glute_max":       ([("pelvis", 0, B_, (.06, 0, -.02)), ("pelvis", 0, B_, (.09, 0, -.09)), ("thigh", .06, d(.4, .9, 0), (0, 0, -.01))], .065),
    "glute_med":       ([("pelvis", 0, d(.6, .8, 0), (.11, 0, .04)), ("pelvis", 0, d(.9, .4, 0), (.14, 0, -.02))], .045),
    "gastroc_medial":  ([("calf", .06, d(-.35, .94, 0), Z), ("calf", .28, d(-.35, .94, 0), Z), ("calf", .5, B_, Z)], .03),
    "gastroc_lateral": ([("calf", .06, d(.4, .92, 0), Z), ("calf", .28, d(.45, .9, 0), Z), ("calf", .45, B_, Z)], .028),
    "soleus":          ([("calf", .45, d(.75, .65, 0), Z), ("calf", .72, B_, Z)], .03),
    "biceps":          ([("upperarm", .25, F, Z), ("upperarm", .55, F, Z), ("upperarm", .86, F, Z)], .03),
    "triceps_long":    ([("upperarm", .12, d(-.3, .95, 0), Z), ("upperarm", .5, d(-.3, .95, 0), Z), ("upperarm", .86, B_, Z)], .028),
    "triceps_lateral": ([("upperarm", .18, d(.6, .8, .2), Z), ("upperarm", .5, d(.55, .83, 0), Z), ("upperarm", .78, d(.3, .95, 0), Z)], .026),
    "forearm_flexors": ([("lowerarm", .08, d(-.5, -.85, 0), Z), ("lowerarm", .55, d(-.6, -.8, 0), Z)], .026),
    "forearm_extensors": ([("lowerarm", .08, d(.6, .8, 0), Z), ("lowerarm", .55, d(.7, .7, 0), Z)], .026),
    "brachioradialis": ([("lowerarm", .02, d(.75, -.65, 0), Z), ("lowerarm", .45, d(.8, -.6, 0), Z)], .022),
    "front_delt":      ([("upperarm", -.04, d(.2, -.95, .3), Z), ("upperarm", .24, d(.2, -.98, 0), Z)], .034),
    "side_delt":       ([("upperarm", -.04, d(.6, 0, .8), Z), ("upperarm", .26, d(.9, 0, .45), Z)], .036),
    "rear_delt":       ([("upperarm", -.04, d(.2, .95, .3), Z), ("upperarm", .24, d(.2, .98, 0), Z)], .033),
    "upper_chest":     ([("spine_03", .95, F, (.03, 0, 0)), ("spine_03", .95, F, (.09, 0, 0)), ("spine_03", .9, F, (.15, 0, -.01))], .036),
    "mid_chest":       ([("spine_03", .5, F, (.035, 0, 0)), ("spine_03", .6, F, (.10, 0, 0)), ("spine_03", .78, F, (.16, 0, 0))], .045),
    "lats":            ([("spine_02", .1, d(.5, .87, 0), (.06, 0, 0)), ("spine_03", .2, d(.75, .66, 0), (.10, 0, 0)), ("spine_03", .7, d(.9, .45, 0), (.14, 0, 0))], .06),
    "traps":           ([("neck_01", .1, d(.3, .95, 0), (.04, 0, 0)), ("spine_03", .95, d(.4, .9, .2), (.11, 0, 0)), ("spine_03", .55, B_, (.05, 0, 0))], .05),
    "rhomboids":       ([("spine_03", .35, B_, (.045, 0, 0)), ("spine_03", .75, B_, (.07, 0, 0))], .035),
    "abs":             ([("spine_01", 0, F, (.03, 0, -.04)), ("spine_02", 0, F, (.032, 0, 0)), ("spine_03", .1, F, (.035, 0, 0))], .032),
    "obliques":        ([("spine_01", .3, d(.85, -.5, 0), (.09, 0, 0)), ("spine_02", .5, d(.9, -.4, 0), (.11, 0, 0))], .04),
    "erectors":        ([("spine_01", 0, B_, (.03, 0, -.03)), ("spine_02", .5, B_, (.03, 0, 0)), ("spine_03", .3, B_, (.035, 0, 0))], .026),
}
GROUPS = {
    "quads": ["rectus_femoris", "vastus_lateralis", "vastus_medialis"],
    "hamstrings": ["biceps_femoris", "semitendinosus"],
    "glutes": ["glute_max", "glute_med"], "calves": ["gastroc_medial", "gastroc_lateral", "soleus"],
    "biceps": ["biceps", "brachioradialis"], "triceps": ["triceps_long", "triceps_lateral"],
    "forearms": ["forearm_flexors", "forearm_extensors", "brachioradialis"],
    "chest": ["upper_chest", "mid_chest"], "back": ["lats", "traps", "rhomboids"],
    "shoulders": ["front_delt", "side_delt", "rear_delt"], "core": ["abs", "obliques"],
}
WIDEN = {"lats": 1.7, "glute_max": 1.5, "upper_chest": 1.55, "mid_chest": 1.55, "abs": 1.2, "erectors": 1.2, "traps": 1.5}
MID = ("pelvis", "spine_01", "spine_02", "spine_03", "neck_01")

def _rest(body):
    k = body.shape_key_add(name="_m", from_mix=True)
    P = np.array([tuple(body.matrix_world @ p.co) for p in k.data]); body.shape_key_remove(k); return P

def _texels(body, P):
    """Rasterise visible triangles in UV space -> (pixel index, 3D rest position, normal)."""
    me = body.data; me.calc_loop_triangles()
    keep = body.vertex_groups["body"].index
    vis = np.array([any(g.group == keep for g in v.groups) for v in me.vertices])
    uv = np.zeros(len(me.loops) * 2); me.uv_layers.active.data.foreach_get("uv", uv); uv = uv.reshape(-1, 2)
    nt = len(me.loop_triangles)
    lv = np.zeros(nt * 3, int); me.loop_triangles.foreach_get("vertices", lv); lv = lv.reshape(-1, 3)
    ll = np.zeros(nt * 3, int); me.loop_triangles.foreach_get("loops", ll); ll = ll.reshape(-1, 3)
    pix = np.full((RES, RES), -1, np.int64); pos = np.zeros((RES, RES, 3), np.float32)
    for t in range(nt):
        vv = lv[t]
        if not vis[vv].all(): continue
        u = uv[ll[t]] * RES
        x0, y0 = np.floor(u.min(0)).astype(int); x1, y1 = np.ceil(u.max(0)).astype(int)
        x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, RES - 1), min(y1, RES - 1)
        if x1 < x0 or y1 < y0: continue
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        a, b, c = u
        den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-12: continue
        l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
        l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den
        l3 = 1 - l1 - l2
        m = (l1 >= -.02) & (l2 >= -.02) & (l3 >= -.02)
        if not m.any(): continue
        p = l1[m, None] * P[vv[0]] + l2[m, None] * P[vv[1]] + l3[m, None] * P[vv[2]]
        iy = (ys[m] - .5).astype(int); ix = (xs[m] - .5).astype(int)
        pos[iy, ix] = p; pix[iy, ix] = 1
    return pix >= 0, pos

def _surface(P, vis, a, axis, dd):
    r = P - a; along = r @ axis
    m = vis & (np.abs(along) < 0.018) & (np.linalg.norm(r, axis=1) < 0.3)
    if not m.any(): return a
    rr = r[m]; s = (rr / np.linalg.norm(rr, axis=1)[:, None]) @ dd
    return P[m][np.argmax(s)]

def build(body, rig, out_npz):
    P = _rest(body)
    keep = body.vertex_groups["body"].index
    vis = np.array([any(g.group == keep for g in v.groups) for v in body.data.vertices])
    mask, pos = _texels(body, P)
    idx = np.argwhere(mask); Q = pos[mask]          # texel positions
    mw = rig.matrix_world
    store = {}
    for name, (pts, hw) in MUSCLES.items():
        W = np.zeros(len(Q), np.float32); S = np.zeros(len(Q), np.float32)
        for side, sx in (("l", 1), ("r", -1)):
            cl = []
            for base, t, dr, off in pts:
                bo = rig.data.bones[base if base in MID else f"{base}_{side}"]
                h, tl = mw @ bo.head_local, mw @ bo.tail_local
                a = h.lerp(tl, t) + Vector((off[0] * sx, off[1], off[2]))
                axis = (tl - h).normalized(); dd = Vector((dr.x * sx, dr.y, dr.z)).normalized()
                dd = (dd - axis * dd.dot(axis)).normalized()
                cl.append(_surface(P, vis, np.array(a), np.array(axis), np.array(dd)))
            cl = np.array(cl)
            seg = np.concatenate([np.linspace(cl[k], cl[k + 1], 12, endpoint=False) for k in range(len(cl) - 1)] + [cl[-1:]])
            lo, hi = seg.min(0) - hw - .01, seg.max(0) + hw + .01
            sel = np.where(((Q >= lo) & (Q <= hi)).all(1))[0]
            if not len(sel): continue
            q = Q[sel]
            dist = np.linalg.norm(q[:, None, :] - seg[None, :, :], axis=2)
            k = dist.argmin(1); dm = dist[np.arange(len(q)), k]
            u = k / (len(seg) - 1)
            taper = np.sin(np.pi * np.clip(u * .9 + .05, 0, 1)) ** .5
            lim = hw * WIDEN.get(name, 1.45) * (.5 + .5 * taper)
            w = np.clip(1 - (dm / lim) ** 3, 0, 1)
            tan = seg[np.minimum(k + 1, len(seg) - 1)] - seg[np.maximum(k - 1, 0)]
            tan /= np.linalg.norm(tan, axis=1)[:, None] + 1e-9
            rel = q - seg[k]
            across = np.cross(tan, rel); across = np.linalg.norm(across, axis=1) * np.sign((np.cross(tan, np.array([0, 0, 1.])) * rel).sum(1) + 1e-9)
            stripe = .5 + .5 * np.sin(across * 950 + np.sin(u * 9) * .8)
            better = w > W[sel]
            W[sel[better]] = w[better]; S[sel[better]] = stripe[better]
        img_w = np.zeros((RES, RES), np.uint8); img_s = np.zeros((RES, RES), np.uint8)
        img_w[idx[:, 0], idx[:, 1]] = (W * 255).astype(np.uint8); img_s[idx[:, 0], idx[:, 1]] = (S * 255).astype(np.uint8)
        store["w_" + name] = img_w; store["s_" + name] = img_s
        print("MUSCLE", name, int((W > .1).sum()))
    np.savez_compressed(out_npz, **store)

def paint(names, npz, img_name="Anatomy"):
    """-> bpy image: R = glow (0-1), G = fibre detail, B = rim (edges and seams between lit muscles)."""
    z = np.load(npz)
    sel = []
    for nm in names: sel += GROUPS.get(nm, [nm])
    glow = np.zeros((RES, RES), np.float32); det = np.zeros_like(glow); rim = np.zeros_like(glow)
    for nm in sel:
        w = z["w_" + nm] / 255.; s = z["s_" + nm] / 255.
        line = np.clip(1 - np.abs(w - glow) / .07, 0, 1) * (np.minimum(w, glow) > .12)
        rim = np.maximum(rim, line)
        b = w > glow
        det[b] = s[b]; glow = np.maximum(glow, w)
    edge = np.clip(1 - np.abs(glow - .1) / .07, 0, 1) * (glow > 0)
    rim = np.maximum(rim, edge)
    rgba = np.dstack([glow, det, rim, np.ones_like(glow)]).astype(np.float32)
    im = bpy.data.images.get(img_name) or bpy.data.images.new(img_name, RES, RES, alpha=True, float_buffer=True)
    im.colorspace_settings.name = "Non-Color"
    im.pixels.foreach_set(rgba.ravel()); im.pack()
    return im
