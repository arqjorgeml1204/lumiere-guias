# Lumière Autómata · una calle de la CDMX que no existe, armada en 8 pasos, todo en código (sin fotos ni texturas bajadas).
# Cada paso suma algo a los anteriores y renderiza un cuadro 1080x1920 con EEVEE. Imprime los datos reales de cada paso
# (edificios, triángulos, materiales, charcos, ángulo del sol, niebla) en <salida>/datos.json.
# Uso: blender -b -P calle_8_pasos.py -- <carpeta_salida> [pasos=1-8] [muestras=64]
import bpy, bmesh, math, random, json, os, sys

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else "mi_calle")
PASOS = [int(x) for x in (argv[1].split("-") if len(argv) > 1 else ["1", "8"])]
PASOS = list(range(PASOS[0], PASOS[-1] + 1))
MUESTRAS = int(argv[2]) if len(argv) > 2 else 64
os.makedirs(OUT, exist_ok=True)

NOMBRES = {1: "Bloques", 2: "Modelo", 3: "Color", 4: "Textura", 5: "Materiales", 6: "Cielo", 7: "Sol", 8: "Aire"}
COLORES = [(0.80, 0.33, 0.25), (0.93, 0.72, 0.30), (0.35, 0.55, 0.62), (0.88, 0.55, 0.62), (0.55, 0.70, 0.45),
           (0.92, 0.88, 0.78), (0.70, 0.30, 0.40), (0.95, 0.62, 0.35)]  # fachadas de colonia: terracota, mostaza, azul añil, rosa…
SOL_ELEV = 6.0      # grados sobre el horizonte, al fondo de la calle
NIEBLA = 0.006      # densidad del vapor (caja sobre la calle)
SOL_ROT = float(os.environ.get("SOL_ROT", "0"))  # giro del sol del cielo (Nishita) para que quede al fondo de la calle


def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(nombre, color=(0.6, 0.6, 0.6), rough=0.8, metal=0.0, emis=None):
    m = bpy.data.materials.get(nombre) or bpy.data.materials.new(nombre)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emis:
        b.inputs["Emission Color"].default_value = (*emis, 1)
        b.inputs["Emission Strength"].default_value = 4.0
    return m


def bump(m, escala=40.0, fuerza=0.35, ladrillo=False):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    if ladrillo:
        t = nt.nodes.new("ShaderNodeTexBrick"); t.inputs["Scale"].default_value = escala
        t.inputs["Mortar Size"].default_value = 0.015
        nt.links.new(tc.outputs["Object"], t.inputs["Vector"])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs["Factor"].default_value = 0.35
        mix.inputs["A"].default_value = b.inputs["Base Color"].default_value
        nt.links.new(t.outputs["Color"], mix.inputs["B"]); nt.links.new(mix.outputs["Result"], b.inputs["Base Color"])
        alto = t.outputs["Fac"]
    else:
        t = nt.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = escala; t.inputs["Detail"].default_value = 8
        nt.links.new(tc.outputs["Object"], t.inputs["Vector"]); alto = t.outputs["Fac"]
    bn = nt.nodes.new("ShaderNodeBump"); bn.inputs["Strength"].default_value = fuerza
    nt.links.new(alto, bn.inputs["Height"]); nt.links.new(bn.outputs["Normal"], b.inputs["Normal"])


def caja(nombre, loc, dim, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = nombre; o.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return o


def plano(nombre, loc, dim, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = nombre; o.scale = (dim[0], dim[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    return o


def calle(paso):
    """Arma la escena hasta el paso dado. Devuelve los datos reales del paso."""
    random.seed(72)
    gris = mat("gris", (0.55, 0.55, 0.55), 0.9)
    con_color = paso >= 3
    asfalto = mat("asfalto", (0.06, 0.06, 0.065) if con_color else (0.45, 0.45, 0.45), 0.85)
    banqueta = mat("banqueta", (0.55, 0.52, 0.48) if con_color else (0.6, 0.6, 0.6), 0.9)
    if paso >= 4:
        bump(asfalto, 120, 0.5); bump(banqueta, 6, 0.25, ladrillo=True)
    if paso >= 5:
        asfalto.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.7
    L = 140.0  # largo de la calle (m)
    plano("asfalto", (0, L / 2 - 10, 0), (9, L + 20), asfalto)
    for s in (-1, 1):
        caja(f"banqueta_{s}", (s * 6.0, L / 2 - 10, 0.08), (3.0, L + 20, 0.16), banqueta)
    edificios, charcos = 0, 0
    y = -6.0
    i = 0
    while y < L:
        for s in (-1, 1):
            ancho = random.uniform(7, 12); alto = random.choice([7.5, 10.5, 13.5, 16.5])
            fondo = 10.0; x = s * (7.5 + fondo / 2)
            if con_color:
                c = COLORES[(i + (s > 0) * 3) % len(COLORES)]
                fm = mat(f"fachada_{i}_{s}", c, 0.85)
                if paso >= 4:
                    bump(fm, 3.0 if (i % 3 == 0) else 25.0, 0.3, ladrillo=(i % 3 == 0))
            else:
                fm = gris
            caja(f"edificio_{i}_{s}", (x, y + ancho / 2, alto / 2), (fondo, ancho - 0.3, alto), fm)
            edificios += 1
            if paso >= 2:  # modelo: ventanas, balcones, cornisa y puerta en cada pieza
                vid = mat("vidrio", (0.05, 0.07, 0.09) if con_color else (0.3, 0.3, 0.3), 0.05 if paso >= 5 else 0.9,
                          0.0)
                if paso >= 5:
                    vid.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 1.0
                herr = mat("herreria", (0.03, 0.03, 0.03) if con_color else (0.35, 0.35, 0.35), 0.4, 0.8 if paso >= 5 else 0.0)
                cant = mat("cantera", (0.78, 0.74, 0.66) if con_color else (0.62, 0.62, 0.62), 0.9)
                if paso >= 4: bump(cant, 30, 0.4)
                cara = s * 7.5
                pisos = int(alto // 3)
                cols = max(2, int((ancho - 1.5) // 2.4))
                for p in range(pisos):
                    z = 1.6 + p * 3.0
                    for k in range(cols):
                        yy = y + 1.4 + k * (ancho - 2.0) / max(1, cols - 1) if cols > 1 else y + ancho / 2
                        if p == 0 and k == cols // 2:
                            caja("puerta", (cara - s * 0.02, yy, 1.25), (0.2, 1.3, 2.5), herr)
                            continue
                        caja("ventana", (cara - s * 0.02, yy, z), (0.2, 1.1, 1.8), vid)
                        caja("marco", (cara + s * 0.0, yy, z + 1.0), (0.3, 1.4, 0.18), cant)
                        if p >= 1 and k % 2 == 0:
                            caja("balcon", (cara + s * 0.45, yy, z - 0.95), (0.9, 1.6, 0.12), cant)
                            caja("barandal", (cara + s * 0.88, yy, z - 0.45), (0.04, 1.6, 0.9), herr)
                caja("cornisa", (cara + s * 0.25, y + ancho / 2, alto - 0.3), (0.6, ancho - 0.3, 0.45), cant)
        if paso >= 2 and i % 2 == 0:  # postes de luz
            for s in (-1, 1):
                pm = mat("poste", (0.05, 0.08, 0.06) if con_color else (0.35, 0.35, 0.35), 0.5, 0.6 if paso >= 5 else 0)
                bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=5.0, location=(s * 4.9, y + 2, 2.5))
                bpy.context.active_object.data.materials.append(pm)
                foco = mat("foco", (1, 0.85, 0.6), 0.3, 0, emis=(1.0, 0.75, 0.45) if paso >= 7 else None)
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(s * 4.9, y + 2, 5.1))
                bpy.context.active_object.data.materials.append(foco)
        y += 11.0; i += 1
    if paso >= 5:  # charcos: espejo de agua sobre el asfalto
        agua = mat("charco", (0.02, 0.02, 0.025), 0.02, 0.0)
        for (cx, cy, rx, ry) in [(-1.5, 6, 1.6, 2.6), (2.2, 14, 1.1, 1.8), (-0.6, 24, 2.4, 1.3), (1.8, 33, 1.0, 2.2),
                                 (-2.4, 45, 1.5, 1.0), (0.4, 58, 1.8, 2.8), (2.6, 70, 1.2, 1.5), (-1.2, 85, 2.0, 1.4),
                                 (1.0, 100, 1.4, 2.0)]:
            bpy.ops.mesh.primitive_circle_add(vertices=24, radius=1, fill_type="NGON", location=(cx, cy, 0.012))
            o = bpy.context.active_object; o.scale = (rx, ry, 1); o.data.materials.append(agua); charcos += 1

    # cámara a la altura de una persona, al centro de la calle, mirando al fondo
    bpy.ops.object.camera_add(location=(0.6, -9.0, 1.65), rotation=(math.radians(88), 0, 0))
    cam = bpy.context.active_object; cam.data.lens = 22; bpy.context.scene.camera = cam

    # mundo y luz
    w = bpy.data.worlds.new("mundo"); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]
    if paso < 6:
        bg.inputs["Color"].default_value = (0.75, 0.75, 0.75, 1); bg.inputs["Strength"].default_value = 0.9
    else:
        sky = nt.nodes.new("ShaderNodeTexSky")
        try:
            sky.sky_type = "NISHITA"
        except Exception:
            pass
        for a, v in (("sun_elevation", math.radians(SOL_ELEV)), ("sun_rotation", math.radians(SOL_ROT)), ("air_density", 1.4),
                     ("dust_density", 3.0), ("sun_intensity", 0.6 if paso >= 7 else 0.15)):
            if hasattr(sky, a): setattr(sky, a, v)
        nt.links.new(sky.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.22
    if paso >= 7:  # sol bajo, al fondo de la calle: entra de frente y alarga las sombras
        bpy.ops.object.light_add(type="SUN", rotation=(math.radians(-(90 - SOL_ELEV)), 0, 0))
        sol = bpy.context.active_object; sol.data.energy = 9.0; sol.data.color = (1.0, 0.72, 0.45)
        sol.data.angle = math.radians(1.5)
    elif paso >= 1:
        bpy.ops.object.light_add(type="SUN", rotation=(math.radians(35), math.radians(20), 0))
        f = bpy.context.active_object; f.data.energy = 0.0 if paso == 3 else 1.2  # paso 3: color plano, sin luz
    if paso >= 8:  # aire: volumen en el mundo (vapor ligero) para que se vean los rayos de sol
        # en EEVEE la niebla del mundo se come el cielo: va en una caja que cubre solo la calle
        vm = bpy.data.materials.new("vapor"); vm.use_nodes = True; vn = vm.node_tree
        vn.nodes.remove(vn.nodes["Principled BSDF"])
        vol = vn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = NIEBLA
        vol.inputs["Color"].default_value = (1.0, 0.88, 0.75, 1); vol.inputs["Anisotropy"].default_value = 0.8
        vn.links.new(vol.outputs["Volume"], vn.nodes["Material Output"].inputs["Volume"])
        caja("vapor", (0, 60, 13), (44, 150, 26), vm)

    # datos reales del paso
    dg = bpy.context.evaluated_depsgraph_get(); tris = 0
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); tris += len(me.loop_triangles); o.to_mesh_clear()
    return {"paso": paso, "nombre": NOMBRES[paso], "edificios": edificios, "triangulos": tris,
            "materiales": len([m for m in bpy.data.materials if m.users]), "imagenes": len(bpy.data.images),
            "charcos": charcos, "sol_grados": SOL_ELEV if paso >= 7 else None, "niebla": NIEBLA if paso >= 8 else None}


def render(paso, ruta):
    sc = bpy.context.scene
    for motor in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            sc.render.engine = motor; break
        except TypeError:
            continue
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    ee = sc.eevee
    for a, v in (("taa_render_samples", MUESTRAS), ("use_shadows", True), ("use_raytracing", True),
                 ("use_volumetric_shadows", True), ("volumetric_tile_size", "4"), ("volumetric_end", 160.0)):
        if hasattr(ee, a):
            try: setattr(ee, a, v)
            except Exception: pass
    try:
        sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    sc.render.image_settings.file_format = "PNG"; sc.render.filepath = ruta
    bpy.ops.render.render(write_still=True)


datos = []
for p in PASOS:
    limpiar()
    d = calle(p)
    render(p, os.path.join(OUT, f"P072_paso{p}_{NOMBRES[p].lower()}.png"))
    datos.append(d); print("PASO", json.dumps(d, ensure_ascii=False), flush=True)
json.dump(datos, open(os.path.join(OUT, "datos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("LISTO", OUT)
