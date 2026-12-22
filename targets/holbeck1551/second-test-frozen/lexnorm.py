import re
def norm(w):
    w=w.lower().replace('y','i').replace('v','u').replace('j','i'); w=re.sub(r'(.)\1+',r'\1',w)
    if len(w)>2 and w.endswith('e'): w=w[:-1]
    return w
