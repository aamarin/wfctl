import model
def rd(t, d, e): return dict(at=t*10+2, entries=e, digest=f"d{d}")
def sc(n): return dict(kind="review", time=n*10, reviewed=f"r{n}")
A=("open","applied"); O=("open",None)
r={1:rd(1,1,{"PR-001":A}),2:rd(2,2,{"PR-001":A}),3:rd(3,3,{"PR-001":A}),4:rd(4,4,{"PR-001":O})}
def h(rounds): return dict(links={}, lines=[("PR-001",3,frozenset())], scan=[sc(i) for i in (1,2,3,4)], digest="d4", rounds=rounds)
print("complete:", model.count(h(r),"PR-001"))
print("round 3 file gone, number kept:", model.count(h({k:v for k,v in r.items() if k!=3}),"PR-001"))
print("round 3 file moved, review 4 saved as 003:", model.count(h({1:r[1],2:r[2],3:r[4]}),"PR-001"))
