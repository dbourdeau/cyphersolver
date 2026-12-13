"""Run in Blender or with bpy. Produce a compact flat-shaded relief in local units."""
from pathlib import Path
from math import pi, sin, cos
from array import array
import bpy

# Three rings of fluting around a compass rose. The grooves catch the raking light.
bpy.ops.wm.read_factory_settings(use_empty=True)
vertices, faces, tones = [], [], []


def face(tone, *indices):
    faces.append(indices)
    tones.append(tone)


def ring(profile, segments, tone, fluted=False):
    start = len(vertices)
    for i in range(segments):
        a = 2 * pi * i / segments
        for r, z in profile:
            offset = .009 * (i % 2) if fluted else 0
            vertices.append(((r + offset) * cos(a), (r + offset) * sin(a), z))
    step = len(profile)
    for i in range(segments):
        j = start + i * step
        k = start + ((i + 1) % segments) * step
        for h in range(step - 1):
            face(tone, j+h, k+h, k+h+1, j+h+1)


ring([(.001, .04), (.97, .04), (.998, .023), (.998, -.05), (.97, -.07), (.001, -.07)], 128, 1)
ring([(.92, .04), (.933, .078), (.965, .078), (.99, .04)], 192, 0, True)
for radius in (.89, .745, .715, .235, .19):
    ring([(radius-.014, .04), (radius, .071), (radius+.014, .04)], 112, 0)
for count, inner, outer, z, width in [(96,.78,.865,.074,.012), (16,.11,.69,.18,.126)]:
    for i in range(count):
        a = 2*pi*i/count
        tip = outer if i%2==0 else outer*.72 if count==16 else outer-.036
        j = len(vertices)
        for r, delta, height in [(inner,-width,.041), (tip,0,.041), (inner,width,.041), (inner+.04,0,z)]:
            vertices.append((r*cos(a)-delta*sin(a), r*sin(a)+delta*cos(a), height))
        face(0,j,j+1,j+3)
        face(2,j+3,j+1,j+2)
        face(0,j+2,j,j+3)
ring([(.001,.24),(.06,.23),(.12,.18),(.13,.125)], 16, 2)
mesh = bpy.data.meshes.new("Cyphersolver rose")
mesh.from_pydata(vertices, [], faces)
mesh.update()
obj = bpy.data.objects.new("Ledger medal", mesh)
bpy.context.collection.objects.link(obj)
for name in ("Gilt", "Enamel", "Polished"):
    obj.data.materials.append(bpy.data.materials.new(name))
for polygon, tone in zip(mesh.polygons, tones):
    polygon.material_index = tone
mesh.calc_loop_triangles()
# Three blocks, each prefixed with a triangle count. Signed xyz in ten-thousandths.
output = array('h')
for tone in range(3):
    triangles = [t for t in mesh.loop_triangles if t.material_index == tone]
    output.append(len(triangles))
    for t in triangles:
        for i in t.vertices:
            output.extend(round(c*10000) for c in mesh.vertices[i].co)
if __import__('sys').byteorder != "little":
    output.byteswap()
(Path(__file__).resolve().parents[1] / "docs/exhibit/medal.bin").write_bytes(output.tobytes())
