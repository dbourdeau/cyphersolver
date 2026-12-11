"""Part 1 of BENCHMARK.md: can a walker reach every waypoint through the exported glb?

usage: python -I tools/walk_score.py model/sultanhasan.glb [tools/waypoints.json] [likeness/walk_map.png]

The glb's triangles are sampled into voxels 0.3 m across and 0.15 m high. A cell is standable when it is solid and the 1.8 m above it is empty and at
least 0.3 m clear of walls. Neighbouring standable cells connect when they differ by at most two voxels in height (a 0.3 m step).
Every waypoint is reached if a standable cell within 2 m across and 1.5 m up or down lies in the same connected region as the
start. Instanced meshes (the lamps) and line objects (chains) are ignored. Writes a top-down map of the reached cells.
"""
import json, struct, sys
import numpy as np
from scipy import ndimage

P = 0.3                      # voxel size across, metres
PY = 0.15                    # voxel size up: fine enough for 0.19 m stair risers
HEAD = 12                    # 12 voxels = 1.8 m of headroom
STEP = 2                     # a step of up to 2 voxels (0.3 m)
CTYPE = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NCOMP = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


def read_glb(path):
    b = open(path, 'rb').read()
    assert b[:4] == b'glTF'
    off, js, binc = 12, None, None
    while off < len(b):
        ln, typ = struct.unpack_from('<I4s', b, off); chunk = b[off + 8: off + 8 + ln]; off += 8 + ln
        if typ == b'JSON': js = json.loads(chunk)
        elif typ == b'BIN\x00': binc = chunk
    return js, binc


def accessor(js, binc, i):
    a = js['accessors'][i]; bv = js['bufferViews'][a['bufferView']]
    dt = np.dtype(CTYPE[a['componentType']]); n = NCOMP[a['type']]
    start = bv.get('byteOffset', 0) + a.get('byteOffset', 0); stride = bv.get('byteStride', 0)
    if stride and stride != dt.itemsize * n:
        raw = np.frombuffer(binc, np.uint8, count=stride * (a['count'] - 1) + dt.itemsize * n, offset=start)
        return np.stack([np.frombuffer(raw[k * stride: k * stride + dt.itemsize * n].tobytes(), dt) for k in range(a['count'])])
    return np.frombuffer(binc, dt, count=a['count'] * n, offset=start).reshape(a['count'], n)


def node_matrix(nd):
    if 'matrix' in nd: return np.array(nd['matrix'], float).reshape(4, 4).T
    t = nd.get('translation', [0, 0, 0]); r = nd.get('rotation', [0, 0, 0, 1]); s = nd.get('scale', [1, 1, 1])
    x, y, z, w = r
    R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M


def triangles(js, binc):
    out = []
    def walk(i, parent):
        nd = js['nodes'][i]; M = parent @ node_matrix(nd)
        if 'mesh' in nd and 'EXT_mesh_gpu_instancing' not in nd.get('extensions', {}):
            for pr in js['meshes'][nd['mesh']]['primitives']:
                if pr.get('mode', 4) != 4: continue
                v = accessor(js, binc, pr['attributes']['POSITION']).astype(float)
                v = (np.c_[v, np.ones(len(v))] @ M.T)[:, :3]
                idx = accessor(js, binc, pr['indices']).ravel() if 'indices' in pr else np.arange(len(v))
                out.append(v[idx].reshape(-1, 3, 3))
        for c in nd.get('children', []): walk(c, M)
    for r in js['scenes'][js.get('scene', 0)]['nodes']: walk(r, np.eye(4))
    return np.concatenate(out)


def voxelize(tris, lo, shape):
    grid = np.zeros(shape, bool)
    e1, e2 = tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]
    n = np.ceil(np.maximum(np.linalg.norm(e1, axis=1), np.linalg.norm(e2, axis=1)) / (PY * .45)).astype(int) + 1
    for k in np.unique(n):                     # sample each triangle on a barycentric lattice fine enough to leave no gaps
        sel = np.where(n == k)[0]
        for c0 in range(0, len(sel), max(1, 400000 // (k * k))):
            s = sel[c0: c0 + max(1, 400000 // (k * k))]
            u, w = np.meshgrid(np.arange(k + 1), np.arange(k + 1)); m = u + w <= k; u, w = u[m] / k, w[m] / k
            pts = tris[s, 0][:, None] + e1[s][:, None] * u[None, :, None] + e2[s][:, None] * w[None, :, None]
            ijk = np.floor((pts.reshape(-1, 3) - lo) / np.array([P, PY, P])).astype(int)
            ok = np.all((ijk >= 0) & (ijk < shape), axis=1); ijk = ijk[ok]
            grid[ijk[:, 0], ijk[:, 1], ijk[:, 2]] = True
    return grid


def label_steps(stand):
    """Connected regions of standable voxels: 4-neighbours across, up or down by at most STEP voxels. Returns an int32 array, 0 = not standable."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ids = np.full(stand.shape, -1, np.int32); flat = np.flatnonzero(stand); ids.flat[flat] = np.arange(len(flat), dtype=np.int32)
    rows, cols = [], []
    X, Y, Z = stand.shape
    for dx, dz in ((1, 0), (0, 1)):
        for dy in range(-STEP, STEP + 1):
            a = stand[:X - dx, max(0, -dy):Y - max(0, dy), :Z - dz]
            b = stand[dx:, max(0, dy):Y + min(0, dy), dz:]
            both = a & b
            if not both.any(): continue
            ia = ids[:X - dx, max(0, -dy):Y - max(0, dy), :Z - dz][both]; ib = ids[dx:, max(0, dy):Y + min(0, dy), dz:][both]
            rows.append(ia); cols.append(ib)
    r = np.concatenate(rows); c = np.concatenate(cols)
    n, comp = connected_components(coo_matrix((np.ones(len(r), np.int8), (r, c)), shape=(len(flat), len(flat))), directed=False)
    lab = np.zeros(stand.shape, np.int32); lab.flat[flat] = comp + 1
    return lab


def main():
    glb = sys.argv[1]; wpf = sys.argv[2] if len(sys.argv) > 2 else 'tools/waypoints.json'; png = sys.argv[3] if len(sys.argv) > 3 else 'likeness/walk_map.png'
    js, binc = read_glb(glb); tris = triangles(js, binc); wp = json.load(open(wpf))
    lo = np.array([-95., -1.0, -80.]); hi = np.array([95., 37.0, 80.])
    VS = np.array([P, PY, P]); shape = tuple(np.ceil((hi - lo) / VS).astype(int))
    tris = tris[np.all(tris.reshape(-1, 9)[:, 1::3] < hi[1] + 1, axis=1)]
    g = voxelize(tris, lo, shape)
    # the open ground round the building is the street: make the voxel layer at y=0 solid outside the model's own floor
    k0 = int(np.floor((0.0 - lo[1]) / PY)); g[:, k0, :] |= True
    above = np.zeros_like(g)                   # any solid in the HEAD voxels above
    for d in range(1, HEAD + 1): above[:, :-d, :] |= g[:, d:, :]
    knee = np.zeros_like(g)                    # the same, starting one voxel up: a neighbour's next step (0.3 m) is not a wall
    for d in range(STEP + 1, HEAD + 1): knee[:, :-d, :] |= g[:, d:, :]
    blocked = above | ndimage.binary_dilation(knee, structure=np.array([[[0, 1, 0], [1, 1, 1], [0, 1, 0]]], bool).transpose(1, 0, 2))   # 0.3 m body radius, per layer
    stand = g & ~blocked
    stand[:, -HEAD - 1:, :] = False
    del above, knee, blocked
    lab = label_steps(stand)

    def cells_near(x, y, z):
        i0, i1 = int((x - 2 - lo[0]) / P), int((x + 2 - lo[0]) / P) + 1
        m0, m1 = int((z - 2 - lo[2]) / P), int((z + 2 - lo[2]) / P) + 1
        if y is None: k_lo, k_hi = 0, shape[1]
        else: k_lo, k_hi = max(0, int((y - 1.5 - lo[1]) / PY)), int((y + 1.5 - lo[1]) / PY) + 1
        sub = lab[max(0, i0):i1, k_lo:k_hi, max(0, m0):m1]; return set(np.unique(sub[sub > 0]).tolist())

    s = wp['start']; start = cells_near(s['x'], s['y'], s['z'])
    # the start region: the largest street region near the start point
    sizes = {l: int((lab == l).sum()) for l in start}
    if not sizes: print('start not standable'); return
    S = max(sizes, key=sizes.get)
    res = []
    for p in wp['points']:
        if p.get('x') is None: res.append((p['name'], False, 'not traced')); continue
        near = cells_near(p['x'], p['y'], p['z'])
        res.append((p['name'], S in near, 'reached' if S in near else ('standable but cut off' if near else 'nowhere to stand')))
    sp = next(p for p in wp['points'] if p['name'] == 'sahn'); sn = cells_near(sp['x'], sp['y'], sp['z'])
    S2 = max(sn, key=lambda l: int((lab == l).sum())) if sn else None
    inside = [p['name'] for p in wp['points'] if p.get('x') is not None and S2 in cells_near(p['x'], p['y'], p['z'])]
    print('diagnostic, reached from the sahn instead of the street:', ', '.join(inside) or 'nothing')
    n_ok = sum(r[1] for r in res)
    for name, ok, why in res: print(f"{'PASS' if ok else 'FAIL'}  {name}: {why}")
    print(f"walk score: {n_ok}/{len(res)} waypoints ({100 * n_ok / len(res):.0f}%)")
    reach = (lab == S); area = reach.any(axis=1).sum() * P * P
    print(f"reachable floor plan area: {area:.0f} m2 (street included)")
    try:
        from PIL import Image
        b0, b1 = int((-.5 - lo[1]) / PY), int((3.5 - lo[1]) / PY)      # the map shows the street and the ground floor only (not the roof)
        top = np.where(reach[:, b0:b1, :].any(axis=1), 255, 0).astype(np.uint8)
        k1, k2 = int((1.9 + .6 - lo[1]) / PY), int((1.9 + 1.8 - lo[1]) / PY); solid = g[:, k1:k2, :].any(axis=1)   # walls at walking height on the main floor
        img = np.stack([np.where(solid, 120, 30), np.maximum(top, np.where(solid, 110, 30)), np.where(solid, 100, 30)], -1).astype(np.uint8)
        img[top > 0] = [90, 200, 120]
        if S2 is not None: img[((lab[:, b0:b1, :] == S2).any(axis=1)) & (top == 0)] = [90, 140, 220]
        Image.fromarray(img.transpose(1, 0, 2)).resize((shape[0] * 2, shape[2] * 2), Image.NEAREST).save(png); print('wrote', png)
    except Exception as e: print('no map:', e)
    json.dump({'score': n_ok, 'of': len(res), 'points': [{'name': a, 'ok': b, 'why': c} for a, b, c in res]}, open(png.rsplit('.', 1)[0] + '.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
