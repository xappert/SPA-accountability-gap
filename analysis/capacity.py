"""Capacity check: weekend hours vs. estimated issue hours. Run: python analysis/capacity.py"""
import datetime as dt
H={1:(3,4),2:(2,3),3:(18,24),4:(5,6),5:(2,3),6:(6,10),7:(12,18),8:(3,4),9:(3,5),10:(2,3),11:(12,18),12:(24,36),13:(10,12),14:(5,6),15:(10,12),16:(5,6),17:(12,18),18:(30,42),19:(6,12),20:(5,6),21:(18,30)}
# capacity: weekends from Sat 2026-12-19 through the weekend before a deadline
def weekends(end):
    d=dt.date(2026,12,19); n=0
    while d+dt.timedelta(days=1)<=end: n+=1; d+=dt.timedelta(days=7)
    return n
for label,end in [("Jan 31 (M1 due)",dt.date(2027,1,31)),("Mar 31",dt.date(2027,3,31)),("Jun 30 (end of H1)",dt.date(2027,6,30))]:
    w=weekends(end); print(f"{label}: {w} weekends -> {4*w}-{5*w} h (4-5 h/weekend)")
lo=sum(a for a,b in H.values()); hi=sum(b for a,b in H.values())
print(f"Full scope, all 21 issues: {lo}-{hi} h")
to_sub=[k for k in H if k!=20]
# lightweight scenario
L=dict(H)
del L[21]; del L[13]; del L[16]          # defer agent; drop H4
L[3]=(12,15); L[7]=(8,12); L[18]=(24,32); L[12]=(18,26)  # 15 sources; pilot 30; ~8k-word paper; smaller corpus
llo=sum(a for a,b in L.values()); lhi=sum(b for a,b in L.values())
print(f"Lightweight scope: {llo}-{lhi} h, issues: {sorted(L)}")
cap=weekends(dt.date(2027,6,30))
for name,(a,b) in [("full",(lo,hi)),("light",(llo,lhi))]:
    print(f"{name}: weekends needed at 4.5 h = {a/4.5:.0f}-{b/4.5:.0f} (available to Jun 30: {cap})")
# when would lightweight submission (#20 done) land at 4.5 h/weekend?
for name,h in [("light-low",llo),("light-high",lhi),("full-low",lo),("full-high",hi)]:
    wk=-(-h//4.5); d=dt.date(2026,12,19)+dt.timedelta(days=7*(wk-1)+1)
    print(f"{name}: {h} h -> submission around {d}")
print("---")
N=dict(L)
N[17]=(5,8); N[4]=(3,4); N[12]=(12,18); N[11]=(8,12); N[18]=(18,24); N[3]=(10,12); N[5]=(0,0); del N[5]
nlo=sum(a for a,b in N.values()); nhi=sum(b for a,b in N.values())
print(f"Research note (5-6k words, 2022-26 decisions, short NSW section): {nlo}-{nhi} h")
for name,h,rate in [("note-low",nlo,4.5),("note-high",nhi,4.5),("light-low@6h",llo,6),("light-high@6h",lhi,6)]:
    wk=-(-h//rate); d=dt.date(2026,12,19)+dt.timedelta(days=7*(wk-1)+1)
    print(f"{name}: {h} h at {rate} h/wk -> submission around {d}")
