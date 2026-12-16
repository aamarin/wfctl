import model
def rd(n, e): return dict(at=n*10+2, entries=e, digest=f"d{n}")
def sc(n): return dict(kind="review", time=n*10, reviewed=f"r{n}")
A=("open","applied"); F=("fixed",None); O=("open",None)
h=dict(links={"PR-003":"PR-001"}, lines=[], scan=[sc(1),sc(2),sc(3),sc(4)], digest="d4",
  rounds={1:rd(1,{"PR-001":A}), 2:rd(3,{"PR-002":O}), 3:rd(4,{"PR-002":O,"PR-003":O})})
print("omitted finding, true 2:", model.count(h,"PR-003"))
h["rounds"][2]["entries"]["PR-001"]=F; h["rounds"][3]["entries"]["PR-001"]=F
print("same, PR-001 still listed:", model.count(h,"PR-003"))
def hist(lost):
    r={1:rd(1,{"PR-001":A}),2:rd(2,{"PR-001":O,"PR-004":A}),3:rd(3,{"PR-001":O,"PR-004":O}),4:rd(4,{"PR-001":A,"PR-004":O}),5:rd(5,{"PR-001":O,"PR-004":A}),6:rd(6,{"PR-001":O,"PR-004":O})}
    links={"PR-004":"PR-001"}
    if lost: del r[2]; links={}
    return dict(links=links, lines=[("PR-004",3,frozenset())], scan=[sc(i) for i in range(1,7)], digest="d6", rounds=r)
for l in (False,True):
    print("round 2 lost" if l else "complete", "PR-004:", model.count(hist(l),"PR-004"), "PR-001:", model.count(hist(l),"PR-001"))
