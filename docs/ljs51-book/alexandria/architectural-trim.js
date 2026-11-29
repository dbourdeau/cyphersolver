// Ornament is a finish on an existing wall, not an independent obstacle.
// These helpers consume the exact wall/opening records used by world.js.
const EPSILON = 1e-7;

const overlaps = (a0, a1, b0, b1) => a1 > b0 + EPSILON && b1 > a0 + EPSILON;

export function openingExclusions(wall, bottom, top, clearance = .025) {
  const cuts = [];
  for (const opening of wall.openings || []) {
    const left = opening.center - opening.width / 2;
    const right = opening.center + opening.width / 2;
    const sill = opening.bottom || 0, head = sill + opening.height;
    const profile = wall.trim || {};
    const add = extra => cuts.push({ start: left - extra - clearance, end: right + extra + clearance });
    if (overlaps(bottom, top, sill, head)) add(profile.jambWidth || 0);
    if (overlaps(bottom, top, head - .01, head + (profile.lintelTop || 0))) add(profile.lintelOverhang || 0);
    if (sill > 0 && overlaps(bottom, top, sill - (profile.sillDrop || 0), sill + (profile.sillDrop || 0))) add(profile.sillOverhang || 0);
  }
  return cuts.sort((a, b) => a.start - b.start);
}

export function wallSpans(wall, { start, end, bottom, top, clearance = .025, edgeInset = .012 }) {
  if (top > wall.height + EPSILON || bottom < -EPSILON || top <= bottom) return [];
  let spans = [{ start: Math.max(start, wall.start + edgeInset), end: Math.min(end, wall.end - edgeInset) }];
  for (const cut of openingExclusions(wall, bottom, top, clearance)) {
    spans = spans.flatMap(span => {
      if (!overlaps(span.start, span.end, cut.start, cut.end)) return [span];
      return [{ start: span.start, end: Math.min(span.end, cut.start) }, { start: Math.max(span.start, cut.end), end: span.end }]
        .filter(piece => piece.end - piece.start > .025);
    });
  }
  return spans.filter(span => span.end - span.start > .025);
}

export function wallSurface(walls, { x, z, yaw = 0 }) {
  const nx = Math.sin(yaw), nz = Math.cos(yaw);
  if (Math.abs(nx * nz) > 1e-6) throw new Error('Wall ornament requires an axis-aligned wall face.');
  const axis = Math.abs(nx) > .5 ? 'x' : 'z';
  const fixed = axis === 'x' ? x : z, along = axis === 'x' ? z : x;
  const candidates = walls.filter(wall => wall.axis === axis && along >= wall.start - EPSILON && along <= wall.end + EPSILON)
    .sort((a, b) => Math.abs(a.fixed - fixed) - Math.abs(b.fixed - fixed));
  const wall = candidates[0];
  if (!wall || Math.abs(wall.fixed - fixed) > wall.thickness / 2 + .5) throw new Error(`No supporting wall for ornament at ${x}, ${z}.`);
  const normal = axis === 'x' ? Math.sign(nx) : Math.sign(nz);
  const face = wall.fixed + normal * wall.thickness / 2;
  return {
    wall, axis, along, normal, yaw,
    direction: axis === 'x' ? -normal : normal,
    x: axis === 'x' ? face : x,
    z: axis === 'z' ? face : z,
    face,
  };
}

export function wholeMotifTiles(start, end, preferredWidth, minimumWidth = preferredWidth * .68) {
  const length = end - start;
  if (length < minimumWidth) return [];
  const count = Math.max(1, Math.round(length / preferredWidth));
  const width = length / count;
  return Array.from({ length: count }, (_, index) => ({ start: start + index * width, end: start + (index + 1) * width }));
}

export function createArchitecturalTrim(ctx) {
  const { THREE, scene, architecturalWalls, within, place, box } = ctx;
  if (!architecturalWalls?.length) throw new Error('Architectural trim needs the built wall specifications.');
  const audit = scene.userData.architecturalTrim ||= { walls: architecturalWalls, pieces: [], omittedPanels: [] };
  const color = value => value && !value.isColor ? new THREE.Color(value) : value;

  function emit(surface, { id, material, start, end, y, height, depth = .018, plane = false, offset, tint }) {
    const width = end - start;
    if (width <= .001 || height <= .001) return;
    const along = (start + end) / 2, u = (along - surface.along) * surface.direction;
    // Solid finishes embed 2 mm into the wall. Paint lies on that finish, not
    // centimetres in front of it; the backing supplies real visible end faces.
    const out = offset ?? (depth / 2 - .002);
    within(surface.x, 0, surface.z, surface.yaw, () => {
      if (plane) place('plane', material, u, y, out, width, height, 1, 0, 0, 0, color(tint));
      else box(material, u, y, out, width, height, depth, 0, color(tint));
    });
    audit.pieces.push({ id, material, geometry: plane ? 'plane' : 'box', axis: surface.axis, fixed: surface.wall.fixed,
      face: surface.face, normal: surface.normal, start, end, bottom: y - height / 2, top: y + height / 2,
      outwardMin: plane ? out : out - depth / 2, outwardMax: plane ? out : out + depth / 2 });
  }

  function layout(spec, bottom = spec.y - spec.height / 2, top = spec.y + spec.height / 2) {
    const surface = wallSurface(architecturalWalls, spec);
    const spans = wallSpans(surface.wall, { start: surface.along - spec.length / 2, end: surface.along + spec.length / 2,
      bottom, top, clearance: spec.clearance });
    return { surface, spans };
  }

  function boxOnWall(spec) {
    const { surface, spans } = layout(spec);
    for (const span of spans) emit(surface, { ...spec, ...span });
    return spans;
  }

  function band(spec) {
    const { surface, spans } = layout(spec);
    const edge = spec.edgeWidth ?? .025, depth = spec.depth ?? .018;
    for (const span of spans) {
      // Every remaining wall section is a finished field, including short
      // returns too narrow for a complete repeat. No symbol is texture-cropped.
      emit(surface, { ...spec, ...span, material: spec.backingMaterial || 'ochre', depth });
      const tiles = wholeMotifTiles(span.start + edge, span.end - edge, spec.motifWidth, spec.minimumMotifWidth);
      for (const tile of tiles) emit(surface, { ...spec, ...tile, plane: true, offset: depth - .001 });
      for (const end of [span.start, span.end - edge]) emit(surface, { ...spec, start: end, end: end + edge,
        material: spec.edgeMaterial || 'ochre', depth: depth + .006 });
    }
    return spans;
  }

  function panel(spec) {
    const surface = wallSurface(architecturalWalls, spec);
    const surround = .05, fullWidth = spec.width + surround * 2;
    const bottom = spec.y - spec.height / 2 - surround, top = spec.y + spec.height / 2 + surround;
    const spans = wallSpans(surface.wall, { start: surface.wall.start, end: surface.wall.end, bottom, top, clearance: .035 });
    const possible = spans.filter(span => span.end - span.start >= fullWidth).map(span => {
      const center = Math.max(span.start + fullWidth / 2, Math.min(span.end - fullWidth / 2, surface.along));
      return { center, shift: Math.abs(center - surface.along) };
    }).sort((a, b) => a.shift - b.shift);
    const fit = possible[0];
    if (!fit || fit.shift > (spec.maxShift ?? .6)) {
      audit.omittedPanels.push({ id: spec.id, reason: 'No unbroken wall field for the whole motif.' });
      return false;
    }
    const start = fit.center - spec.width / 2, end = fit.center + spec.width / 2;
    emit(surface, { ...spec, start, end, material: 'ochre', depth: .010 });
    emit(surface, { ...spec, start, end, plane: true, offset: .009 });
    for (const edge of [start - .045, end]) emit(surface, { ...spec, start: edge, end: edge + .045,
      material: 'ochre', y: spec.y, height: spec.height + .09, depth: .025, tint: undefined });
    for (const y of [bottom + .0225, top - .0225]) emit(surface, { ...spec, start: start - .045, end: end + .045,
      material: 'ochre', y, height: .045, depth: .025, tint: undefined });
    return true;
  }

  return { boxOnWall, band, panel };
}
