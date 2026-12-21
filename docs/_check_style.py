"""Keep the stylesheets to one set of corners, shadows, typefaces and colours (21 Dec 2026).

  corners    border-radius is 0, 50% or a token: --r-xs, --r-sm, --radius, --r-pill (an ellipse like a wax blot is art, not a corner)
  typefaces  font-family is a token; a real name belongs in the token's own definition, in fonts.css, or in EXCEPTIONS
  colours    each file has a budget of distinct literal colours, and
  shadows    of distinct literal box-shadows, in _style_budget.json. A budget only goes down: use the tokens at the top of
             style.css instead of a new one, or drop another. --write records lower counts; it never raises one.

python docs/_check_style.py [--write]      exit 1 on a problem. _check_writeup.py --gate (CI) runs it; the build prints it.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
BUDGET = HERE / '_style_budget.json'
CORNER = re.compile(r'(?:0|50%|100%|inherit|var\(--(?:r-xs|r-sm|radius|r-pill)\))(?:\s+(?:0|50%|var\(--(?:r-xs|r-sm|radius|r-pill)\)))*')
EXCEPTIONS = ('Amiri', 'Arial Black', 'Arial,Helvetica', 'Fraunces', 'system-ui')      # Arabic text, and lettering drawn as part of a picture

def files():
    return sorted([*HERE.glob('*.css'), *(HERE / 'exhibit').glob('*.css')])

def measure(text):
    s = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    colours = {c.lower() for c in re.findall(r'#[0-9a-f]{3,8}\b|rgba?\([^)]*\)', s, re.I)}
    shadows = {v.strip() for v in re.findall(r'box-shadow:([^;}]+)', s) if not re.fullmatch(r'none|var\(--shadow(?:-sm)?\)', v.strip().replace(' !important', ''))}
    return s, {'colours': len(colours), 'shadows': len(shadows)}

def problems():
    budget = json.loads(BUDGET.read_text(encoding='utf-8')) if BUDGET.exists() else {}
    out, now = [], {}
    for f in files():
        name = f.relative_to(HERE).as_posix()
        s, n = measure(f.read_text(encoding='utf-8')); now[name] = n
        for v in re.findall(r'border(?:-(?:top|bottom)-(?:left|right))?-radius:([^;}\n]+)', s):
            v = v.replace('!important', '').strip()
            if '/' not in v and not CORNER.fullmatch(v): out.append(f'{name}: border-radius:{v} is not a token (--r-xs, --r-sm, --radius, --r-pill)')
        if name != 'fonts.css':
            for v in re.findall(r'font-family:([^;}\n]+)', s):
                if not v.strip().startswith(('var(', 'inherit')) and not any(x in v for x in EXCEPTIONS): out.append(f'{name}: font-family:{v.strip()} is not a token')
        for k, x in n.items():
            top = budget.get(name, {}).get(k, 0)
            if x > top: out.append(f'{name}: {x} literal {k}, its budget is {top} (_style_budget.json): use a token')
        if s.count('{') != s.count('}'): out.append(f'{name}: {s.count("{")} opening braces, {s.count("}")} closing')
    return out, now, budget

def report():
    out = problems()[0]
    print('style: ' + ('ok' if not out else f'{len(out)} problem(s)'))
    for x in out: print('  ' + x)
    return len(out)

if __name__ == '__main__':
    if '--write' in sys.argv:
        _, now, old = problems()
        BUDGET.write_text(json.dumps({f: {k: min(x, old[f][k]) if f in old else x for k, x in n.items()} for f, n in now.items()}, indent=1) + '\n', encoding='utf-8')
    sys.exit(1 if report() else 0)
