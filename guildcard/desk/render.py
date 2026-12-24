"""Renders the desk behind the console, seen from straight above. Not part of the daily update: the pictures are kept in this folder.

  blender -b -P guildcard/desk/render.py -- TEXTURE_DIR OUT_DIR [day|night|day-m|night-m ...]

TEXTURE_DIR holds walnut_veneer_02-{Diffuse,Rough,nor_gl}.jpg from Poly Haven (CC0, https://polyhaven.com/a/walnut_veneer_02).
Lengths are those of handheld.py (millimetres, y down); one Blender unit is 10 mm. The desk surface lines up exactly.
"""
import bpy, math, sys
from mathutils import Vector

TEX, OUT, *WHICH = sys.argv[sys.argv.index("--") + 1:]
U = .1
pt = lambda x, y, z=0: Vector((x * U, -y * U, z * U))
HEIGHT = 1400  # mm from the desk to the camera
# frame centre x y, width, pixels: a little larger than what handheld.view() shows
FRAMES = {"": (80, 86.3, 328, 184.5, 1312, 738), "-m": (80, 56, 206, 115.875, 1280, 720)}


def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    return m, n, l, n["Principled BSDF"]


def wood():
    m, n, l, b = mat("wood")
    tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); l.new(tc.outputs["Object"], mp.inputs[0])
    mp.inputs["Scale"].default_value = (1 / 62, 1 / 62, 1); mp.inputs["Location"].default_value = (.36, .13, 0)  # a metre of veneer drawn at 62 cm: the figure still reads at this size
    img = {}
    for k in ("Diffuse", "Rough", "nor_gl"):
        t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{TEX}/walnut_veneer_02-{k}.jpg"); l.new(mp.outputs[0], t.inputs[0]); img[k] = t
        if k != "Diffuse": t.image.colorspace_settings.name = "Non-Color"
    # oiled walnut: deepen the pale raw veneer and open up the grain
    bw = n.new("ShaderNodeRGBToBW"); l.new(img["Diffuse"].outputs[0], bw.inputs[0])
    r = n.new("ShaderNodeValToRGB"); l.new(bw.outputs[0], r.inputs[0]); e = r.color_ramp.elements
    e[0].position, e[0].color = .13, (.028, .011, .005, 1); e[1].position, e[1].color = .42, (.33, .155, .068, 1)
    for p, c in ((.22, (.095, .038, .016, 1)), (.31, (.19, .083, .035, 1))): q = e.new(p); q.color = c
    l.new(r.outputs[0], b.inputs["Base Color"])
    rr = n.new("ShaderNodeMapRange"); l.new(img["Rough"].outputs[0], rr.inputs[0]); rr.inputs[3].default_value, rr.inputs[4].default_value = .3, .56; l.new(rr.outputs[0], b.inputs["Roughness"])
    nm = n.new("ShaderNodeNormalMap"); nm.inputs[0].default_value = 1.3; l.new(img["nor_gl"].outputs[0], nm.inputs[1]); l.new(nm.outputs[0], b.inputs["Normal"])
    return m


def lathe(name, prof, m, seg=160):
    v, f, k = [], [], len(prof)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        v += [(r * U * math.cos(a), r * U * math.sin(a), z * U) for r, z in prof]
    for i in range(seg):
        for j in range(k - 1): f.append((i * k + j, (i + 1) % seg * k + j, (i + 1) % seg * k + j + 1, i * k + j + 1))
    d = bpy.data.meshes.new(name); d.from_pydata(v, [], f); d.update()
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); d.materials.append(m)
    for p in d.polygons: p.use_smooth = True
    return o


def mug():
    # stoneware: warm white glaze, iron specks, worn to rust where it runs thin over the lip
    m, n, l, b = mat("glaze"); tc = n.new("ShaderNodeTexCoord")
    ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 5.5; ns.inputs["Detail"].default_value = 2; l.new(tc.outputs["Object"], ns.inputs["Vector"])
    sp = n.new("ShaderNodeValToRGB"); l.new(ns.outputs[0], sp.inputs[0]); sp.color_ramp.elements[0].position, sp.color_ramp.elements[1].position = .69, .8
    big = n.new("ShaderNodeTexNoise"); big.inputs["Scale"].default_value = .9; l.new(tc.outputs["Object"], big.inputs["Vector"])
    xyz = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], xyz.inputs[0])
    ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; l.new(big.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .55; l.new(xyz.outputs[2], ad.inputs[2])
    lip = n.new("ShaderNodeValToRGB"); mr = n.new("ShaderNodeMapRange"); l.new(ad.outputs[0], mr.inputs[0]); mr.inputs[1].default_value, mr.inputs[2].default_value = 7.95, 8.35; l.new(mr.outputs[0], lip.inputs[0])
    lip.color_ramp.elements[0].color = (.78, .72, .62, 1); lip.color_ramp.elements[1].color = (.23, .1, .045, 1); q = lip.color_ramp.elements.new(.45); q.color = (.62, .47, .32, 1)
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; l.new(sp.outputs[0], mx.inputs[0]); l.new(lip.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.3, .2, .13, 1)
    l.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .22; b.inputs["Coat Weight"].default_value = .5; b.inputs["Coat Roughness"].default_value = .06
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .12; bp.inputs["Distance"].default_value = .05; l.new(big.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    prof = [(0, 1.5), (26, 1.5), (27.5, 0), (29.5, .6), (31.5, 4), (32.8, 12), (33, 30), (33, 77)]
    prof += [(31.1 + 1.9 * math.cos(a), 78 + 1.9 * math.sin(a)) for a in (math.pi * k / 10 for k in range(11))]
    prof += [(29.2, 70), (29, 20), (27, 10), (22, 6), (0, 5)]
    body = lathe("mug", prof, m)
    cu = bpy.data.curves.new("handle", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .36; cu.bevel_resolution = 8; cu.resolution_u = 24
    s = cu.splines.new("BEZIER"); P = [((31, 66), (10, 3)), ((54, 52), (1, -12)), ((32, 20), (-14, -4))]; s.bezier_points.add(len(P) - 1)
    for q, ((x, z), (dx, dz)) in zip(s.bezier_points, P):
        q.co = (x * U, 0, z * U); q.handle_left = ((x - dx) * U, 0, (z - dz) * U); q.handle_right = ((x + dx) * U, 0, (z + dz) * U)
    h = bpy.data.objects.new("handle", cu); bpy.context.collection.objects.link(h); cu.materials.append(m); h.scale = (1, 1.35, 1)
    # black coffee: nearly opaque, amber where it thins at the wall, a broken ring of fine froth
    c, n, l, b = mat("coffee"); tc = n.new("ShaderNodeTexCoord"); ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(tc.outputs["Object"], ln.inputs[0])
    ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 1.1; ns.inputs["Detail"].default_value = 5; l.new(tc.outputs["Object"], ns.inputs["Vector"])
    ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; l.new(ns.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .7; l.new(ln.outputs["Value"], ad.inputs[2])
    r = n.new("ShaderNodeValToRGB"); mr = n.new("ShaderNodeMapRange"); l.new(ad.outputs[0], mr.inputs[0]); mr.inputs[1].default_value, mr.inputs[2].default_value = 0, 3.4; l.new(mr.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].color = (.012, .005, .002, 1); e[1].color = (.36, .17, .06, 1)
    for p, col in ((.8, (.02, .008, .003, 1)), (.9, (.075, .028, .009, 1)), (.95, (.24, .105, .035, 1))): q = e.new(p); q.color = col
    l.new(r.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .015; b.inputs["IOR"].default_value = 1.34
    vo = n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 9; l.new(tc.outputs["Object"], vo.inputs["Vector"])
    fr = n.new("ShaderNodeMath"); fr.operation = "MULTIPLY"; l.new(vo.outputs[0], fr.inputs[0]); gt = n.new("ShaderNodeMapRange"); l.new(mr.outputs[0], gt.inputs[0]); gt.inputs[1].default_value, gt.inputs[2].default_value = .88, .96; l.new(gt.outputs[0], fr.inputs[1])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5; bp.inputs["Distance"].default_value = .04; l.new(fr.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    cof = lathe("coffee", [(r, 1.3 * math.exp((r - 29.2) / 1.5)) for r in (0, 8, 15, 20, 22, 24, 25, 26, 26.7, 27.3, 27.8, 28.2, 28.6, 28.9, 29.2)], c)
    e = bpy.data.objects.new("cup", None); bpy.context.collection.objects.link(e)
    for o in (body, h, cof): o.parent = e
    cof.location.z = 67 * U
    e.location = pt(199, 44); e.rotation_euler.z = math.radians(-58)
    return [body, h, cof]


def area(name, at, to, size, watt, col):
    d = bpy.data.lights.new(name, "AREA"); d.shape = "DISK"; d.size = size * U; d.energy = watt; d.color = col
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = pt(*at)
    o.rotation_euler = (pt(*to) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


def scene(kind):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    night, phone = kind.startswith("night"), "-m" if kind.endswith("-m") else ""
    s = bpy.context.scene; cx, cy, w, h, px, py = FRAMES[phone]
    bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(wood())
    cup = mug()
    if phone:
        for o in cup: o.hide_render = True  # only a sliver would show beside the console
    # the console itself is drawn in SVG: here it only throws its shadow
    bpy.ops.mesh.primitive_cube_add(size=1, location=pt(80, 93.5, 10)); b = bpy.context.object; b.scale = (159 * U, 186 * U, 19 * U)
    bpy.ops.object.transform_apply(scale=True); bv = b.modifiers.new("b", "BEVEL"); bv.width = 1.5; bv.segments = 10; bv.limit_method = "WEIGHT"
    w_ = b.data.attributes.new("bevel_weight_edge", "FLOAT", "EDGE")  # round the four upright edges like the real shell
    for i, e in enumerate(b.data.edges):
        p, q = (b.data.vertices[v].co for v in e.vertices); w_.data[i].value = float(abs(p.z - q.z) > .5)
    b.visible_camera = False; b.visible_glossy = False
    # a shaded lamp up on the left, the room behind it
    if night:
        area("lamp", (-60, -70, 430), (95, 75, 0), 150, 9500, (1, .7, .42)); area("room", (420, 260, 900), (80, 90, 0), 700, 1500, (.5, .6, 1))
    else:
        area("window", (-260, -240, 620), (90, 80, 0), 240, 27000, (1, .9, .77)); area("room", (400, 300, 900), (80, 90, 0), 800, 5200, (.86, .92, 1))
    # what the coffee mirrors back at the camera: a window by day, the lamp's shade by night
    g, n, l, _ = mat("glow"); em = n.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, .74, .45, 1) if night else (.93, .97, 1, 1); em.inputs[1].default_value = 5 if night else 6; l.new(em.outputs[0], n["Material Output"].inputs[0])
    if night: bpy.ops.mesh.primitive_circle_add(radius=1.3, fill_type="NGON", location=pt(286, 4, 1000)); bpy.context.object.data.materials.append(g)
    else:
        for i in (0, 1):
            for j in (0, 1): bpy.ops.mesh.primitive_plane_add(size=1, location=pt(276 + i * 15, -6 + j * 18, 1000)); q = bpy.context.object; q.scale = (1.3, 1.6, 1); q.data.materials.append(g)
    wd = bpy.data.worlds.new("w"); s.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (.1, .13, .24, 1) if night else (.75, .82, .92, 1); bg.inputs[1].default_value = .5 if night else .5
    cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); bpy.context.collection.objects.link(co); co.location = pt(cx, cy, HEIGHT); s.camera = co
    cam.sensor_width = 36; cam.lens = 36 * HEIGHT / w; cam.clip_end = 1000
    s.render.engine = "CYCLES"; s.cycles.samples = 256; s.cycles.use_denoising = True; s.render.threads_mode = "FIXED"; s.render.threads = 4
    try:
        p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "METAL"; p.get_devices()
        for d in p.devices: d.use = d.type == "METAL"
        s.cycles.device = "GPU"
    except Exception as e: print("CPU", e)
    s.view_settings.view_transform = "Standard"; s.view_settings.exposure = 0
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = px, py, 100
    s.render.image_settings.file_format = "PNG"; s.render.filepath = f"{OUT}/{kind}.png"
    bpy.ops.render.render(write_still=True)


for k in WHICH or ("day", "night", "day-m", "night-m"): scene(k)
