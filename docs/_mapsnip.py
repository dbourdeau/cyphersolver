"""A small static map for the top of a write-up: the routes of the page's letters drawn on land, linked to the Atlas.

Built from docs/atlas.json (places, letters) and docs/_land50.json (Natural Earth 50m land, simplified; same source as the
Atlas). One inline SVG per write-up that has letters on the Atlas; the page keeps working with no script.
"""
import collections, html, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
W = 720
_land = None
_atlas = None


def _load():
    global _land, _atlas
    if _land is None:
        from shapely.geometry import Polygon, MultiPolygon
        from shapely import make_valid
        parts = []
        for p in json.loads((HERE / '_land50.json').read_text(encoding='utf-8')):
            g = make_valid(Polygon(p[0], p[1:]))
            parts += [x for x in getattr(g, 'geoms', [g]) if x.geom_type == 'Polygon']
        _land = MultiPolygon(parts)
        _atlas = json.loads((HERE / 'atlas.json').read_text(encoding='utf-8'))
    return _land, _atlas


def _path(poly, proj):
    d = []
    for r in [poly.exterior] + list(poly.interiors):
        pts = [proj(x, y) for x, y in r.coords]
        d.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(d)


def snippet(slug):
    """The inline-SVG figure for one write-up, or '' when it has no placed letters."""
    land, atlas = _load()
    places = atlas['places']
    letters = [l for l in atlas['letters'] if l['slug'] == slug and l['from'] in places and l['to'] in places]
    if not letters: return ''
    routes = collections.Counter((l['from'], l['to']) for l in letters)
    cnt = collections.Counter()
    for (a, b), n in routes.items(): cnt[a] += n; cnt[b] += n
    lats = [places[n][0] for n in cnt]; lons = [places[n][1] for n in cnt]
    # bounding box, padded, never tighter than a regional view so a one-city page still shows where it is
    clat, clon = (min(lats) + max(lats)) / 2, (min(lons) + max(lons)) / 2
    hlon = max((max(lons) - min(lons)) / 2 * 1.35, 9); hlat = max((max(lats) - min(lats)) / 2 * 1.35, 5)
    k = math.cos(math.radians(clat))
    aspect = (hlon * k) / hlat       # width/height of the window; held to a flat band so the figure stays short on the page
    if aspect > 3.6: hlat = hlon * k / 3.6
    elif aspect < 2.6: hlon = hlat * 2.6 / k
    lat0, lat1, lon0, lon1 = clat - hlat, clat + hlat, clon - hlon, clon + hlon
    H = W * (hlat * 2) / (hlon * 2 * k)
    sx, sy = W / (lon1 - lon0), H / (lat1 - lat0)
    proj = lambda x, y: ((x - lon0) * sx, (lat1 - y) * sy)
    from shapely.geometry import box
    clip = box(lon0 - 1, max(lat0 - 1, -90), lon1 + 1, min(lat1 + 1, 90))
    sel = []
    for p in land.geoms:
        if not p.intersects(clip): continue
        c = p.intersection(clip)
        sel += list(c.geoms) if hasattr(c, 'geoms') else [c]
    landd = ''.join(_path(p, proj) for p in sel if p.geom_type == 'Polygon')
    out = [f'<figure class="mapsnip"><a href="atlas.html#slug={slug}" aria-label="Where these letters travelled: open them on the Atlas">'
           f'<svg viewBox="0 0 {W} {H:.0f}" role="img" aria-label="Map of the routes of this write-up&rsquo;s letters"><rect class="ms-sea" width="{W}" height="{H:.0f}"/>'
           f'<path class="ms-land" d="{landd}"/>']
    for (a, b), n in routes.items():
        (x0, y0), (x1, y1) = proj(places[a][1], places[a][0]), proj(places[b][1], places[b][0])
        dx, dy = x1 - x0, y1 - y0; d = math.hypot(dx, dy)
        w = min(1 + math.log2(n + 1) * .6, 4)
        if d < 3: out.append(f'<circle class="ms-rt" cx="{x0:.1f}" cy="{y0:.1f}" r="7" style="stroke-width:{w:.1f}"/>'); continue
        q = min(.3, 34 / d + .1)
        out.append(f'<path class="ms-rt" style="stroke-width:{w:.1f}" d="M{x0:.1f},{y0:.1f}Q{(x0 + x1) / 2 - dy * q:.1f},{(y0 + y1) / 2 + dx * q:.1f} {x1:.1f},{y1:.1f}"/>')
    ranked = [n for n, _ in cnt.most_common()]
    labelled = []
    for n in ranked:
        x, y = proj(places[n][1], places[n][0])
        out.append(f'<circle class="ms-dot" cx="{x:.1f}" cy="{y:.1f}" r="{2.5 + min(math.sqrt(cnt[n]), 4):.1f}"/>')
        if len(labelled) < 7 and all(abs(x - lx) > 70 or abs(y - ly) > 16 for lx, ly in labelled):
            labelled.append((x, y))
            anchor, tx = ('end', x - 7) if x > W - 90 else ('start', x + 7)
            out.append(f'<text class="ms-lbl" x="{tx:.1f}" y="{y - 6:.1f}" text-anchor="{anchor}">{html.escape(n)}</text>')
    nl = len(letters)
    out.append('</svg></a>'
               f'<figcaption>{nl} letter{"s" if nl != 1 else ""} on the map &middot; <a href="atlas.html#slug={slug}">open on the Atlas</a>'
               ' &middot; Land: Natural Earth</figcaption></figure>')
    return ''.join(out)
