"""rule.py: the route rule as learned so far, and a decoder.
Grid of k columns and n lines, written left to right. Sent: commencement word, then each column in route order, each followed by one blind word."""
ROUTES={6:[(1,'U'),(6,'D'),(2,'U'),(3,'D'),(5,'U'),(4,'D')],
        5:[(4,'U'),(2,'D'),(3,'U'),(1,'D'),(5,'U')]}
ALT5=[(2,'U'),(3,'D'),(5,'U'),(1,'D'),(4,'U')]
def decode(body,n,route,blind=1,lastblind=True):
    """body: words after the commencement word. returns grid rows (list of lists) and the blind words, or None if lengths do not fit"""
    k=len(route); grid=[[None]*k for _ in range(n)]; i=0; blinds=[]
    for ci,(c,d) in enumerate(route):
        seg=body[i:i+n]; i+=n
        if len(seg)<n: return None
        rows=range(n-1,-1,-1) if d=='U' else range(n)
        for r,w in zip(rows,seg): grid[r][c-1]=w
        if blind and (lastblind or ci<k-1): blinds.append(body[i:i+blind]); i+=blind
    return grid,blinds,body[i:]
# Line indicators (commencement words) -> lines, learned from the machine text of matched pages (learn3.py), frozen 25 Dec before any image test
TABLE={'fredonia':3,'russia':4,'dacotah':5,'egypt':6,'burmah':7,'austria':9,'amboy':10,'europe':13,'crimea':6}

# Added after the freeze (25 Dec, from ciphertext-only searches and matched pages, learn4.py): other routes in use
ROUTES_OTHER={'4a':[(1,'U'),(3,'D'),(4,'U'),(2,'D')],     # Poolesville and Louisville, Feb 1862 (learn4: 0248, 0123, 0287, 1097)
              '5b':[(1,'U'),(5,'D'),(2,'U'),(3,'D'),(4,'U')],  # 6-column pattern without column 6 (1129, solver)
              'a5':[(1,'U'),(2,'D'),(4,'U'),(5,'D'),(3,'U')],  # Fort Lyon (Heintzelman), Poolesville; = the alternative 5-column order of learn3 (012-0897)
              'f1':[(1,'U'),(4,'D'),(2,'U'),(5,'D'),(3,'U'),(6,'D')]}  # McClellan's 1861 form 1; Marcy, 27 Feb 1862 (012-0434)  # 6-column pattern without column 6 (1129, solver)
