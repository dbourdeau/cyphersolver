"""Blender 4.5: blender -b -P tools/grand_engine.py, or run with bpy.
CYPHER_SERIF can point at a local bold serif TTF. Only geometry is exported.
"""
import os
from math import cos, sin, tau, pi
from pathlib import Path
from struct import pack

import bpy
from mathutils import Vector
from mathutils.geometry import interpolate_bezier, tessellate_polygon

bpy.ops.wm.read_factory_settings(use_empty=True)
brass, gold, copper, enamel, shadow, steel, garnet, silver, ink = range(9)
palette = [('Brass', 'cf953e'), ('Gilt', 'ffdb80'), ('Copper', 'aa562a'),
           ('Midnight enamel', '102a38'), ('Recess', '221408'), ('Steel', '687786'),
           ('Garnet', 'a5091a'), ('Silver', 'f6e5ba'), ('Black inlay', '110a07')]
materials = []
for name, rgb in palette:
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*[(v/255)**2.2 for v in bytes.fromhex(rgb)], 1)
    mat.metallic = .24 if len(materials) in (enamel, garnet, ink) else .92
    mat.roughness = .24
    materials.append(mat)

verts, polys, components = [], [], []


def xy(r, a):
    return (r*sin(a), r*cos(a))


def face(points, material):
    polys.append((points, material))


def band(rows, n=144, center=(0, 0)):
    """Turn a sequence of radius/height/material triples around the spindle."""
    prev = None
    for r, z, mat in rows:
        ring = [(center[0]+r*sin(i*tau/n), center[1]+r*cos(i*tau/n), z) for i in range(n)]
        if prev:
            for i in range(n):
                face([prev[i], prev[i-1], ring[i-1], ring[i]], mat)
        prev = ring


def rim(r, inner, z, h, mat, bevel=.005, n=144, center=(0, 0)):
    b = min(bevel, (r-inner)/3, h/2)
    band([(r,z,mat),(r,z+h-b,mat),(r-b,z+h,gold),(inner+b,z+h,mat),
          (inner,z+h-b,brass),(inner,z,shadow),(r,z,mat)], n, center)


def relief(outline, z, height, mat, side=shadow):
    for i, p in enumerate(outline):
        q = outline[i-1]
        face([(*q,z), (*p,z), (*p,z+height), (*q,z+height)], side)
    face([(*p,z+height) for p in outline], mat)


def bar(angle, start, end, w, z, h, mat, center=(0, 0)):
    co, si = cos(angle), sin(angle)
    relief([(center[0]+d*si+t*co, center[1]+d*co-t*si)
            for d,t in [(start,-w),(start,w),(end,w),(end,-w)]], z, h, mat)


def screw(center, r, z, angle=0):
    rim(r*1.24, .001, z, .008, shadow, .003, 16, center)
    rim(r, .001, z+.008, .014, gold, .005, 16, center)
    bar(angle,-r*.76,r*.76,r*.12,z+.022,.001,ink,center)


def finish(name):
    mesh = bpy.data.meshes.new(name)
    lookup = {}
    faces = [[lookup.setdefault(p,len(lookup)) for p in pts] for pts,_ in polys]
    mesh.from_pydata(list(lookup), [], faces)
    for m in materials:
        mesh.materials.append(m)
    for polygon, (_, material) in zip(mesh.polygons, polys):
        polygon.material_index = material
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    components.append(obj)
    polys.clear()
    return obj


# Extract closed serif contours. Recess each outline into its individual sector,
# triangulating the surrounding face with holes, then add walls and inlay.
font_path = Path(os.environ.get('CYPHER_SERIF', 'C:/Windows/Fonts/timesbd.ttf'))
font = bpy.data.fonts.load(str(font_path)) if font_path.exists() else bpy.data.fonts[0]


def contours(letter):
    curve = bpy.data.curves.new('Letter', 'FONT')
    curve.body, curve.font = letter, font
    obj = bpy.data.objects.new('Letter', curve)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.convert(target='CURVE')
    loops = []
    for spline in obj.data.splines:
        pts = spline.bezier_points
        loop = []
        for i, p in enumerate(pts):
            prev = pts[i-1]
            samples = 2 if p.handle_left_type=='VECTOR' else 5
            for v in interpolate_bezier(prev.co, prev.handle_right, p.handle_left, p.co, samples)[:-1]:
                if not loop or (v.xy-loop[-1]).length > .0001:
                    loop.append(v.xy)
        if len(loop)>2:
            loops.append(loop)
    bpy.data.objects.remove(obj, do_unlink=True)
    all_points = [p for loop in loops for p in loop]
    low = Vector([min(p[i] for p in all_points) for i in (0,1)])
    high = Vector([max(p[i] for p in all_points) for i in (0,1)])
    return [[(p-(low+high)/2)/(high.y-low.y) for p in loop] for loop in loops]


letters = {letter:contours(letter) for letter in 'ABCDEFGHIKLMNOPQRSTUWXYZ'}


def fill(loops,z,mat):
    points = [(*p,z) for loop in loops for p in loop]
    for tri in tessellate_polygon(loops):
        face([points[i] for i in tri],mat)


def alphabet(n, outer):
    a = 'ABCDEFGHIKLMNOPQRSTU' + ('W' if n==24 else '') + 'XYZ'
    r, w, z, material, bottom = (.857,.069,.123,brass,ink) if outer else (.665,.067,.151,enamel,gold)
    rim(r+w+.018,r-w-.018,z-.045,.034,shadow)
    for radius in (r+w+.007,r-w-.007):
        rim(radius+.008,radius-.008,z-.022,.027,gold)
    for i, letter in enumerate(a):
        angle, half = tau*i/n, pi/n-.002
        scale = min(.083, (2*r*half-.022)/max(abs(p.x)*2 for l in letters[letter] for p in l))
        loops = [[Vector(((r+v.y*scale)*sin(angle)+v.x*scale*cos(angle),
                          (r+v.y*scale)*cos(angle)-v.x*scale*sin(angle))) for v in loop]
                 for loop in letters[letter]]
        sector = [Vector(xy(r+s*w, angle+half*(j/5-1)))
                  for s in (1,-1) for j in (range(11) if s==1 else range(10,-1,-1))]
        fill([sector]+loops,z,material)
        fill(loops,z-.005,bottom)
        for loop in loops+[sector]:
            depth=.012 if loop is sector else .005
            for j,p in enumerate(loop):
                q=loop[j-1]
                face([(*q,z), (*p,z), (*p,z-depth), (*q,z-depth)], copper if outer else brass)
        bar(angle+pi/n,r-w,r+w,.0018,z,.001,ink if outer else gold)
        if not outer:
            bar(angle+pi/n,r-.016,r+.016,.005,z,.002,gold)
        for step in range(5):
            bar(angle+step*tau/n/5,r+w+.001,r+w+.011,.002,z+.005,.001,shadow)
    finish(('Plain' if outer else 'Cipher')+str(n))


# Stepped case, fluted barrel, screw heads, fully finished reverse.
band([(1.01,-.148,copper),(1.037,-.13,gold),(1.037,-.112,brass),(1.018,-.101,brass),
      (1.018,.044,copper),(1.034,.056,gold),(1.034,.075,brass),(1.021,.09,gold),
      (1.006,.09,brass),(.998,.082,copper),(.946,.082,enamel),(.94,.091,gold),
      (.933,.091,brass),(.93,.061,copper),(.925,.042,shadow),(.545,.042,copper),
      (.544,-.098,shadow),(.001,-.098,enamel),(.001,-.148,brass),(1.01,-.148,copper)])
for i in range(180):
    a=tau*i/180
    bar(a,1.017,1.026,.007,-.101,.145,brass)
    bar(a,.951,.992 if i%5==0 else .973,.002,.082,.002,gold)
for i in range(12):
    screw(xy(.975,i*tau/12),.016,.085,i*.71)
for r in [.12,.26,.51,.83,.96]:
    rim(r,r-.016,-.157,.01,gold)
for i in range(72):
    bar(i*tau/72,.52,.82,.003,-.152,.004,shadow)
finish('Case')
# Celestial backing with graduated orbits and a twelve-point star.
rim(.542,.001,-.096,.019,enamel)
for r in (.21,.28,.34,.43,.49,.535):
    rim(r,r-.006,-.077,.005,copper)
for i in range(12):
    a=tau*i/12
    relief([xy(.135,a-.23),xy(.478,a),xy(.135,a+.23)],-.075,.005,brass)
    rim(.022,.001,-.07,.008,silver,.003,12,xy(.495,a))
finish('Firmament')
for n in (23,24):
    alphabet(n,True)
    alphabet(n,False)


# A 72-tooth internal ring drives four 18-tooth pinions and a 36-tooth sun.
# The fixed carrier puts all gear centres on one pitch circle.
unit=.00735
def teeth(n,internal=False,offset=0):
    r=n*unit
    direction=-1 if internal else 1
    for i in range(n):
        q=tau/n
        a=i*q+offset
        relief([xy(r+direction*unit*d,a+q*f) for d,f in
                [(-1.6,-.34),(1.55,-.17),(1.55,.17),(-1.6,.34)]],.028,.041,brass,copper)


rim(.58,unit*73.5,.021,.051,copper)
rim(.574,.558,.072,.012,gold)
teeth(72,True)
finish('Crown')
for n,name in [(18,'Planet'),(36,'Sun')]:
    r=n*unit
    rim(r-unit*1.5,r*.68,.024,.047,brass)
    rim(r*.74,r*.67,.07,.008,gold,.002,64)
    rim(r*.34,.003,.016,.068,copper,.006,48)
    for i in range(6):
        bar(i*pi/3,r*.25,r*.72,r*.07,.03,.029,gold)
    teeth(n,False,pi/n if n==36 else 0)
    screw((0,0),.019,.085,.6)
    finish(name)
# Openwork bridge and compass star.
rim(.288,.267,.087,.037,copper)
rim(.274,.258,.121,.012,gold)
rim(.153,.003,.09,.067,enamel)
for i in range(16):
    a=tau*i/16
    length=[.443,.213,.311,.213][i%4]
    tip=(*xy(length,a),.159)
    peak=(*xy(.11,a),.199)
    left=(*xy(.164,a-.27),.145)
    right=(*xy(.164,a+.27),.145)
    face([tip,left,peak],gold)
    face([tip,peak,right],copper)
    face([tip,right,left],brass)
    if i%2==0:
        screw(xy(.254,a+pi/8),.012,.131,a)
finish('Rose')
rim(.139,.108,.157,.056,brass)
rim(.123,.103,.208,.019,gold)
band([(.0001,.161,garnet),(.107,.218,garnet),(.107,.229,garnet),(.08,.263,garnet),
      (.051,.279,garnet),(.0001,.28,garnet)],12)
for i in range(6):
    rim(.011,.001,.219,.018,gold,.003,10,xy(.108,tau*i/6))
finish('Jewel')
# Radial sliding catches, repeated around the bezel.
bar(0,.906,1.015,.021,.13,.026,copper)
bar(0,.904,1.018,.013,.156,.005,gold)
screw((0,.976),.015,.16)
finish('Catch')

# Store indexed, quantized, material-tagged triangles, grouped by part.
out=Path(__file__).resolve().parents[1]/'docs'/'engine'/'movement.bin'
with out.open('wb') as stream:
    for obj in components:
        mesh=obj.data
        mesh.calc_loop_triangles()
        points,indices={},[]
        for triangle in mesh.loop_triangles:
            for v in triangle.vertices:
                xyz=tuple(round(x*30000) for x in mesh.vertices[v].co)
                key=(*xyz,triangle.material_index)
                indices.append(points.setdefault(key,len(points)))
        stream.write(pack('<II',len(points),len(indices)))
        for p in points:
            stream.write(pack('<4h',*p))
        stream.write(pack(f'<{len(indices)}H',*indices))
        print(obj.name,len(points),len(indices)//3)
# Keep the .blend inspectable with only the first pair of alphabets showing.
for ob in components[4:6]:
    ob.hide_set(True)
    ob.hide_render=True
for index,radius in [(7,54*unit),(11,0)]:
    for i in range(4):
        obj=components[index]
        if i:
            obj=obj.copy()
            bpy.context.scene.collection.objects.link(obj)
        angle=i*pi/2+pi/4
        obj.location=(*xy(radius,angle),0)
        obj.rotation_euler.z=-angle+(pi/18 if index==7 else 0)
print(out,out.stat().st_size)
