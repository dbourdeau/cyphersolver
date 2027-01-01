# Where the world's secret writing survives (docs/secret-world/)

An interactive globe of this project's coverage by culture and century. Built 1 Jan 2027.

- **Lights:** letters of `docs/atlas.json` and open entries of `docs/atlas-open.json` (date and place needed). `lights.py` packs them.
- **Beams:** archives of `docs/coverage-sweeps.json` with at least one sweep. The 65 archives that only hold a catalogued item are left out.
- **Land and mist:** `evidence/trad_*.json`, one object per culture. Each claim names the repo file it rests on. `found`, `described` (no surviving
  example here), `searched_none`, `barely`, `not_searched`; the last two are mist. A wrong "none" is worse than an unknown.
- The evidence was collected by three readers and then compared with its sources by three others; the corrections are in `corrections/`.
- The Arabic span 850-1199 is worded so that it never says "none found". Keep it so.

Rebuild, from the repo root:

    python research/secret_world_visual/lights.py
    python research/secret_world_visual/cultures.py
    python research/secret_world_visual/page.py

`earth.py <natural earth folder> docs/secret-world` makes the map textures (Natural Earth 1:10m, public domain). The tour text is in `page.py`,
the page around it in `index.template.html`; `gl.js`, `app.js` and `page.css` in `docs/secret-world/` are edited by hand.
