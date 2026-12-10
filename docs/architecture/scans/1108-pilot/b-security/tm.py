"""Pilot B for #1108: the data-flow view of `security-findings-filing-opt-in`, in pytm.

The three sides of the record's drawing are pytm Boundaries. Each flow carries
the wfctl threat codes the record's lists attach to it, as an extra attribute
(pytm's pydantic models allow extra fields), so the binding of a code to a flow
is data instead of a marker's position in an SVG.
"""
from pytm import TM, Actor, Boundary, Dataflow, Datastore, Process

tm = TM("security-findings-filing-opt-in")
tm.description = "wfctl files a security finding only where the trunk opts in."
tm.isOrdered = True

agent_side = Boundary("agent (skill)")
wfctl_side = Boundary("wfctl")
trunk_side = Boundary("main's wfctl.json")

agent = Actor("agent")
agent.inBoundary = agent_side
wfctl = Process("wfctl issue")
wfctl.inBoundary = wfctl_side
setting = Datastore("file_security_findings")
setting.inBoundary = trunk_side
tracker = Datastore("tracker")
tracker.inBoundary = trunk_side
branch_config = Datastore("branch wfctl.json")
branch_config.inBoundary = agent_side


def flow(src, dst, name, **codes):
    f = Dataflow(src, dst, name)
    f.wfctl_threats = codes  # {"caught": [...], "accepted": [...], "let_through": [...]}
    return f


flow(agent, wfctl, "--security")
flow(wfctl, setting, "reads main", accepted=["E3"])
flow(wfctl, wfctl, "off or missing", caught=["I1", "I2", "I3", "I5"])
flow(wfctl, tracker, "on", let_through=["L2"])
flow(agent, branch_config, "turns it on", caught=["E1", "E4"])
flow(agent, wfctl, "files as usual", accepted=["I4"], let_through=["L1"])
flow(agent, tracker, "bypasses wfctl", accepted=["E2"])

if __name__ == "__main__":
    tm.process()
