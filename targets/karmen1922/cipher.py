"""Read from the left. A short group never borrows the next group's digit."""
def run(n,gs,role):
    return [g[i:i+2] if i+1<len(g) or g=='|' else '?' for g in gs for i in range(0,len(g),2)]

def at(gs,*want):
    """Index of one run of groups, which must stand exactly once in the copy."""
    hit=[i for i in range(len(gs)) if tuple(gs[i:i+len(want)])==want]
    assert len(hit)==1,(want,hit)
    return hit[0]

def part(gs,group,pairs=slice(None),after=0):
    """Some pairs of one group of a copy. The group must stand there."""
    i=gs.index(group,after)
    return ''.join([group[k:k+2] for k in range(0,len(group),2)][pairs])

def join142(A,B):
    """One text from the two receptions of 142. A = part 3 p. 71, B = part 2 pp. 18-19.
    The choice of copy for each group is Tarruck Wheeler's (issue 5833)."""
    a=lambda first,last:A[at(A,first):at(A,last)+1]
    return (['030819',part(B,'061701',slice(0,1)),part(A,'1706'),part(B,'210607')]   # parokhodom
        +a('021623','250058')+[part(B,'031924')]+a('040412','040412')               # pressu
        +[part(B,'212409'),part(B,'241608'),part(B,'100607')]                       # delegatom
        +['|']+['030819','061706',part(B,'210820',slice(0,2)),part(A,'210932',slice(2,3))]  # parokhoda
        +a('232422','022310')+[part(B,'190216'),part(B,'080700')]                   # intrigam
        +a('072423','271062')+['032419',part(B,'241324'),part(A,'041008',slice(0,1)),part(B,'431002',slice(1,3))]  # perevesti
        +a('230800','230800')+[part(B,'050823'),part(B,'152409'),part(A,'271904'),part(B,'051225')]                # kantselyarskuyu
        +a('290609','041044')+[part(B,'010310',after=40)]                           # the comma, illegible in A
        +A[at(A,'016310'):at(A,'071627')]+[part(B,'070627')]                        # moya
        +[part(B,'190740',slice(0,1)),part(A,'990811',slice(1,3))]+a('061008','061008')                            # rabota
        +[part(B,'232413')]+A[at(A,'060107'):])                                     # nevozmozhna

def join248(A,B):
    """One text from the two receptions of 248. A = part 2 p. 28, B = part 2 p. 20."""
    return (A[:at(A,'061028')]+B[at(B,'061128'):at(B,'103914')]                     # sposoby, perepravy
        +[part(A,'103913')]+B[at(B,'081923'):at(B,'063908')]                        # port Varna
        +A[at(A,'061908'):])                                                        # radio

def edition(n,a):
    gs=next(iter(a.values())).copy()
    if n=='142':
        gs=join142(a['train'],a['copy'])
    if n=='329':
        gs=a['second'].copy()
        assert gs[40]=='034210'
        gs[40]='031210'  # the original reading at this spot
    if n=='233':
        assert gs[25:31]==['010608','582109','273923','080319','081309','242344']
        gs=gs[:25]+gs[31:]
    if n=='248':
        gs=join248(a['transfer'],a['copy'])
    return run(n,gs,'edition')
