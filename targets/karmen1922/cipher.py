"""Read from the left. A short group never borrows the next group's digit."""
def run(n,gs,role):
    return [g[i:i+2] if i+1<len(g) or g=='|' else '?' for g in gs for i in range(0,len(g),2)]

def edition(n,a):
    gs=next(iter(a.values())).copy()
    if n=='329':
        gs=a['second'].copy()
        assert gs[40]=='034210'
        gs[40]='031210'  # the original reading at this spot
    if n=='233':
        assert gs[25:31]==['010608','582109','273923','080319','081309','242344']
        gs=gs[:25]+gs[31:]
    if n=='248':
        # Keep the clearer second reception from the clear stop onwards.
        gs=gs[:gs.index('|',4)]+a['copy'][a['copy'].index('|'):]
    return run(n,gs,'edition')
