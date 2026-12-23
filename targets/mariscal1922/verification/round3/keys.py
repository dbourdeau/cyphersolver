"""Frozen keys, round 3 (written from the pages named, before pages 10.962.1 p2, 5.502.2 p2 and 13.1296.2 p3 were requested)."""
A24="ABCDEFGHIJLMNOPQRSTUVXYZ"
def shift(a,s): return {str((s-1+i)%len(a)+1):c for i,c in enumerate(a)}
pairs="AR EM IT OS LW CX BU GZ".split()
MAR_NOV=shift(A24,17)   # DCXXI.10.962.1, page 1
MAR_JUN=shift(A24,3)    # DCXXI.5.502.2, page 1
FLO={**{c:c for c in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"},**{p[0]:p[1] for p in pairs},**{p[1]:p[0] for p in pairs}}  # DCXXI.13.1296.2, pages 1-2
KEYS=dict(MAR_NOV=MAR_NOV,MAR_JUN=MAR_JUN,FLO=FLO)
