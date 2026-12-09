"""pairs(): the reading-note parser of slips.py, as a module."""
import re, os
# The first-pass batches, relative to this file (was /home/claude/gerlach_next on the working machine; changed 4 Dec 2026).
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "blind", "p20-178")

def pairs(b):
    txt = open(os.path.join(BASE, b, "reading.md"), encoding="utf-8").read()
    res = []
    for sec in re.split(r"^## p\.? ?", txt, flags=re.M)[1:]:
        page = sec.split("\n", 1)[0].strip()
        # text corrections with footnote numbers: ⟨int⟩¹ or ⟨int⟩[1]
        sup = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
        foot = {}
        for m in re.finditer(r"⟨([^⟩]+)⟩(?:\[(\d+)\]|([⁰¹²³⁴⁵⁶⁷⁸⁹]+))", sec):
            n = m.group(2) or m.group(3).translate(sup)
            foot[n] = m.group(1)
        for l in sec.split("\n"):
            l = l.strip()
            m = re.match(r"- (\d+a?)\.(\d+) (\S+) → ⟨([^⟩]+)⟩", l)
            if m:
                res.append((page, "L%02d" % int(m.group(2)), m.group(3), m.group(4))); continue
            m = re.match(r"- (\d+a?)\.(\d+) (\S+): kept as decoded; the judge reads \"([^\"]+)\"", l)
            if m:
                res.append((page, "L%02d" % int(m.group(2)), m.group(3), m.group(4))); continue
            m = re.match(r"(\d+)\. ⟨([^⟩]+)⟩: decoded '([^']+)'", l)
            if m:
                res.append((page, "", m.group(3), m.group(2))); continue
            m = re.match(r"(\d+)\. '([^']+)' as decoded: .*Probable sense: ([^.;]+)", l)
            if m:
                res.append((page, "", m.group(2), m.group(3))); continue
            m = re.match(r"(\d+)\. ⟨([^⟩]+)⟩: decoded \*([^*]+)\*", l)
            if m:
                res.append((page, "", m.group(3), m.group(2))); continue
            m = re.match(r"(\d+)\. (\d+a?)\.(\d+) decoded \*([^*]+)\*\.?$", l)
            if m and m.group(1) in foot:
                res.append((page, "L%02d" % int(m.group(3)), m.group(4), foot[m.group(1)])); continue
            m = re.match(r"(\d+)\. (\d+a?)\.(\d+) \*([^*]+)\*:.*sense probably \*([^*]+)\*", l)
            if m:
                res.append((page, "L%02d" % int(m.group(3)), m.group(4), m.group(5))); continue
    return res


