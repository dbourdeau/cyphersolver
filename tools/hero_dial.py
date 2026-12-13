"""Run with Blender 4.5 (blender -b -P tools/hero_dial.py) or its bpy module.
Build the five parts of the home page dial. Export just geometry, no textures.
"""
from math import cos, sin, tau
from pathlib import Path
from struct import pack

import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
vertices, faces, surfaces = [], [], []
brass, recess, edge, enamel, ruby = range(5)
for name, color in zip(('Brass', 'Groove', 'Polished', 'Enamel', 'Garnet'),
                       [(0.73, .43, .12), (.08, .04, .01), (.95, .66, .26),
                        (.01, .03, .05), (.5, .01, .01)]):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1)
    material.metallic = .25 if name in ('Enamel', 'Garnet') else .9
    material.roughness = .24
    surfaces.append(material)


def point(radius, angle, z):
    vertices.append((sin(angle)*radius, cos(angle)*radius, z))
    return len(vertices)-1


def turn(profile, n=208):
    """Lathe a radius, height, material profile from the outside in."""
    previous = None
    for r, z, mat in profile:
        ring = [point(r, tau*i/n, z) for i in range(n)]
        if previous:
            for i in range(n):
                faces.append(([previous[i], previous[i-1], ring[i-1], ring[i]], mat))
        previous = ring


def rose():
    # Raised, folded compass points, with the short points tucked under the long ones.
    for i in range(16):
        a = tau*i/16
        length, height, width = [(.438, .206, .56), (.235, .173, .34),
                                 (.336, .193, .43), (.235, .173, .34)][i % 4]
        tip = point(length, a, .161)
        mid = point(.078, a, height)
        left = point(.132, a-width, .162)
        right = point(.132, a+width, .162)
        faces.extend([([tip, left, mid], edge), ([tip, mid, right], brass)])


def part(name):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [f for f, _ in faces])
    for material in surfaces:
        mesh.materials.append(material)
    for poly, (_, mat) in zip(mesh.polygons, faces):
        poly.material_index = mat
    mesh.update()
    scene.collection.objects.link(bpy.data.objects.new(name, mesh))
    faces.clear()
    vertices.clear()
    return mesh


turn([(.980,-.07,brass),(1,-.05,edge),(1,-.037,brass),(.984,-.027,edge),
      (.984,.026,recess),(1,.033,edge),(1,.052,brass),(.99,.066,edge),
      (.973,.067,brass),(.968,.06,edge),(.963,.058,recess),(.958,.069,edge),
      (.952,.073,brass),(.934,.073,enamel),(.93,.079,edge),(.925,.079,brass),
      (.925,.025,recess),(.0001,.025,recess)])
# Fine fluting cut into the side of the barrel.
for i in range(156):
    a = tau*i/156
    flute = [[point(r, a+da, z) for da, r in [(-.018,.984),(0,.996),(.018,.984)]]
             for z in (-.027,.028)]
    for j in (0,1):
        faces.append(([flute[0][j+1],flute[0][j],flute[1][j],flute[1][j+1]],brass))
case = part('Fluted case')

turn([(.921,.028,brass),(.921,.079,edge),(.916,.068,edge),(.91,.066,recess),
      (.795,.066,brass),(.789,.073,edge),(.781,.073,brass),(.775,.051,recess),
      (.775,.028,brass),(.921,.028,recess)])
outer = part('Plaintext alphabet')

turn([(.464,.034,recess),(.464,.144,brass),(.457,.155,edge),(.443,.155,brass),
      (.435,.149,edge),(.426,.149,recess),(.001,.149,enamel)])
rose()
compass = part('Compass rose')
turn([(.114,.149,recess),(.114,.206,brass),(.104,.218,edge),(.09,.218,brass),
      (.084,.211,recess),(.08,.225,edge),(.067,.225,brass),(.065,.212,recess)], 96)
turn([(.066,.213,ruby),(.069,.227,ruby),(.055,.252,ruby),(.034,.265,ruby),
      (.0001,.266,ruby)], 12)
gem = part('Garnet and bezel')

turn([(.763,.05,recess),(.763,.101,brass),(.753,.116,edge),(.744,.116,brass),
      (.738,.108,edge),(.73,.107,recess),(.592,.107,enamel),(.584,.115,edge),
      (.576,.115,brass),(.57,.109,edge),(.566,.105,recess),(.505,.105,brass),
      (.501,.109,edge),(.49,.109,brass),(.484,.1,edge),(.47,.09,recess),
      (.47,.05,brass),(.763,.05,recess)])
inner = part('Ciphertext alphabet')

# One indexed mesh, with the surface and assembly order in the fourth short.
points, indices = {}, []
for layer, mesh in enumerate((case, outer, inner, compass, gem)):
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        for v in tri.vertices:
            xyz = tuple(round(x * 30000) for x in mesh.vertices[v].co)
            key = (*xyz, tri.material_index + 8*layer)
            indices.append(points.setdefault(key, len(points)))

out = Path(__file__).resolve().parents[1] / 'docs' / 'hero-dial.bin'
with out.open('wb') as stream:
    stream.write(pack('<I', len(points)))
    for p in points:
        stream.write(pack('<4h', *p))
    stream.write(pack(f'<{len(indices)}H', *indices))
print(out, len(points), 'vertices,', len(indices)//3, 'triangles')
