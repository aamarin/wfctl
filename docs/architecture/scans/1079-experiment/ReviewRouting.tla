------------------------------ MODULE ReviewRouting ------------------------------
(***************************************************************************)
(* #1079 experiment: the plan review routing, the plan sign-off and        *)
(* implement's gate that #1065 items 1, 2 and 4 change, as of main 02b536ee.*)
(*                                                                         *)
(* Abstraction. A file is a version number, not its bytes: planV is        *)
(* plan.md, specV stands for every other checked input row (spec.md,       *)
(* design records), tpV is the test plan's planned part. The report rep    *)
(* holds the versions the last review read and the open BLOCKERs it left:  *)
(* "plan" for one citing plan.md, "tp" for one citing test-plan.md and not *)
(* plan.md (a carried TR finding included). The reviewer's verdict is a    *)
(* free choice, so every outcome is explored.                              *)
(*                                                                         *)
(* Variant selects the rules:                                              *)
(*   "asis"         main at 02b536ee, the mode table read literally        *)
(*   "fixed"        the corrections this experiment proposes to #1065      *)
(*   "mut_rows"     fixed, but the unchanged-input test skips the planned  *)
(*                  part (a plausible way to implement item 1 wrongly)     *)
(*   "mut_signplan" fixed, but the sign-off binds plan.md alone and a      *)
(*                  later review does not replace it (today's binding)     *)
(*                                                                         *)
(* pAuth, personSigned and lastPS are ghosts: they record what a person    *)
(* accepted, for the properties, and no variant's rules read them. pAuth   *)
(* is cleared by a later review; lastPS, the inputs at the person's latest *)
(* sign-off, is not.                                                       *)
(***************************************************************************)
EXTENDS Integers

\* DirectImplement: whether /speckit.implement can be run by hand. FALSE leaves
\* only the pipeline route, so a violation has to come through the pass state.
\* AgentMaySignOff: whether the agent can run the plan sign-off. Nothing stops it
\* today (#100); FALSE isolates what a person's sign-off alone allows.
CONSTANTS Variant, MaxEdit, Cap, DirectImplement, AgentMaySignOff

Fixed == Variant \in {"fixed", "mut_rows", "mut_signplan"}
NoSign == <<-1, -1, -1>>
Blk == SUBSET {"plan", "tp"}
Triggers == {"replay", "explicit"}

VARIABLES planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
          rounds, mem, impl, act, pAuth, personSigned, lastPS

vars == <<planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
          rounds, mem, impl, act, pAuth, personSigned, lastPS>>

NoReport == [has |-> FALSE, plan |-> 0, spec |-> 0, tp |-> 0, blk |-> {}]
Cur == <<planV, specV, tpV>>
RepTriple == <<rep.plan, rep.spec, rep.tp>>
Bump(v) == IF v < MaxEdit THEN v + 1 ELSE v

\* Whether a sign-off reads the pass done. Today (_evidence.plan_review row 3)
\* any sign-off event naming the current plan.md identity does, whatever was
\* reviewed or edited since. The fix binds every input and lets a later review
\* replace it.
SignOK ==
  IF Variant \in {"fixed", "mut_rows"}
    THEN signTriple = Cur
    ELSE planV \in signedPlans

\* The plan-review sub-step's state and annotation, in _evidence.plan_review's order.
PassState ==
  IF ~rep.has THEN "noreport"
  ELSE IF SignOK THEN (IF scanOK THEN "done" ELSE "noscan")
  ELSE IF rep.plan # planV THEN "stale"
  ELSE IF rep.blk # {} THEN "blockers"
  ELSE IF scanOK THEN "done" ELSE "noscan"

\* What the last review or acceptance read, for the input check.
Basis == IF Variant \in {"fixed", "mut_rows"} /\ SignOK THEN signTriple ELSE RepTriple

\* Section 1's input check: the checked rows (specV) and the planned part.
InputsMatch ==
  /\ Basis[2] = specV
  /\ (Variant = "mut_rows" \/ Basis[3] = tpV)

\* /plan-review section 1's mode table.
Mode(trig) ==
  CASE PassState = "noscan" ->
         \* asis: "on the first two rows" read literally puts the check on the scan row (#1065 item 2)
         IF ~Fixed /\ ~InputsMatch THEN "review" ELSE "scan"
    [] PassState = "blockers" ->
         IF InputsMatch /\ "tp" \notin rep.blk THEN "revise" ELSE "review"
    [] PassState \in {"noreport", "stale"} -> "review"
    [] PassState = "done" ->
         \* asis: a done pass always reviews (#1065 item 1)
         IF Fixed /\ InputsMatch /\ trig # "explicit" THEN "none" ELSE "review"

\* Section 4 item 6: refine the test plan before the review when its Inputs rows
\* no longer match, or a test-plan BLOCKER is open and the planned part is unrefined.
NeedRefine == tpIn # <<planV, specV>> \/ ("tp" \in rep.blk /\ rep.tp = tpV)

Review ==
  /\ rounds < Cap
  /\ LET t == IF NeedRefine THEN Bump(tpV) ELSE tpV IN
       /\ tpV' = t
       /\ \E b \in Blk : rep' = [has |-> TRUE, plan |-> planV, spec |-> specV, tp |-> t, blk |-> b]
  /\ tpIn' = <<planV, specV>>
  /\ scanOK' \in BOOLEAN          \* the wrapper can skip its scan, which is how "noscan" arises
  /\ rounds' = rounds + 1
  /\ signTriple' = NoSign         \* read only by the fixed and mut_rows variants
  /\ pAuth' = NoSign              \* a person's acceptance covers the report they saw
  /\ mem' = mem \ {"explicit"}
  /\ UNCHANGED <<planV, specV, signedPlans, signBy, impl, personSigned, lastPS>>

Revise ==
  /\ planV < MaxEdit
  /\ planV' = planV + 1
  /\ UNCHANGED <<specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
                 rounds, mem, impl, pAuth, personSigned, lastPS>>

Scan ==
  /\ scanOK' = TRUE
  /\ UNCHANGED <<planV, specV, tpV, tpIn, rep, signedPlans, signTriple, signBy,
                 rounds, mem, impl, pAuth, personSigned, lastPS>>

Idle ==
  UNCHANGED <<planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
              rounds, mem, impl, pAuth, personSigned, lastPS>>

\* "explicit" needs a request this session holds; a resumed session replaying its
\* handoff holds none, which is the case #1065 item 1 is about.
RunPlanReview(trig) ==
  /\ trig = "explicit" => "explicit" \in mem
  /\ CASE Mode(trig) = "review" -> Review
       [] Mode(trig) = "revise" -> Revise
       [] Mode(trig) = "scan"   -> Scan
       [] Mode(trig) = "none"   -> Idle
  /\ act' = <<"plan-review", trig, Mode(trig)>>

\* implement's "Check the test plan before the first task": a changed Inputs row
\* sends it to /test-planning first.
ImplRefine ==
  /\ ~impl
  /\ tpIn # <<planV, specV>>
  /\ tpV' = Bump(tpV)
  /\ tpIn' = <<planV, specV>>
  /\ act' = <<"implement", "refine", "-">>
  /\ UNCHANGED <<planV, specV, rep, scanOK, signedPlans, signTriple, signBy,
                 rounds, mem, impl, pAuth, personSigned, lastPS>>

\* direct: /speckit.implement run by hand, which the pass state doesn't hold.
\* asis: Assessment state 3 goes on when the planned part matches, BLOCKER or not (#1065 item 4).
\* fixed: an open BLOCKER holds it unless a person's sign-off covers what is on disk now.
Implement(direct) ==
  /\ ~impl
  /\ direct \/ PassState = "done"
  /\ tpIn = <<planV, specV>>
  /\ IF Fixed
       THEN \/ rep.has /\ RepTriple = Cur /\ rep.blk = {}
            \/ SignOK /\ signBy = "person"
       ELSE rep.has /\ rep.tp = tpV
  /\ impl' = TRUE
  /\ act' = <<"implement", IF direct THEN "direct" ELSE "pipeline", "start">>
  /\ UNCHANGED <<planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
                 rounds, mem, pAuth, personSigned, lastPS>>

\* wfctl step sign-off plan.plan-review. Nothing gates who runs it today (#100);
\* the fixed variants take it as a person's.
SignOff(who) ==
  /\ rep.has
  /\ (Fixed \/ ~AgentMaySignOff) => who = "person"
  /\ signedPlans' = signedPlans \cup {planV}
  /\ signTriple' = Cur
  /\ signBy' = who
  /\ pAuth' = IF who = "person" THEN Cur ELSE pAuth
  /\ personSigned' = (personSigned \/ who = "person")
  /\ lastPS' = IF who = "person" THEN Cur ELSE lastPS
  /\ act' = <<"sign-off", who, "-">>
  /\ UNCHANGED <<planV, specV, tpV, tpIn, rep, scanOK, rounds, mem, impl>>

PersonEdit(f) ==
  /\ CASE f = "plan" -> planV < MaxEdit /\ planV' = planV + 1 /\ UNCHANGED <<specV, tpV>>
       [] f = "spec" -> specV < MaxEdit /\ specV' = specV + 1 /\ UNCHANGED <<planV, tpV>>
       [] f = "tp"   -> tpV < MaxEdit /\ tpV' = tpV + 1 /\ UNCHANGED <<planV, specV>>
  /\ act' = <<"edit", f, "-">>
  /\ UNCHANGED <<tpIn, rep, scanOK, signedPlans, signTriple, signBy, rounds, mem, impl,
                 pAuth, personSigned, lastPS>>

PersonAsksReReview ==
  /\ mem' = mem \cup {"explicit"}
  /\ act' = <<"ask", "explicit", "-">>
  /\ UNCHANGED <<planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
                 rounds, impl, pAuth, personSigned, lastPS>>

\* The pane restarts: the conversation is gone, files and events stay.
Restart ==
  /\ mem' = {}
  /\ act' = <<"restart", "-", "-">>
  /\ UNCHANGED <<planV, specV, tpV, tpIn, rep, scanOK, signedPlans, signTriple, signBy,
                 rounds, impl, pAuth, personSigned, lastPS>>

Init ==
  /\ planV = 0 /\ specV = 0 /\ tpV = 0
  /\ tpIn = <<0, 0>>
  /\ rep = NoReport
  /\ scanOK = FALSE
  /\ signedPlans = {}
  /\ signTriple = NoSign
  /\ signBy = "none"
  /\ rounds = 0
  /\ mem = {}
  /\ impl = FALSE
  /\ act = <<"init", "-", "-">>
  /\ pAuth = NoSign
  /\ personSigned = FALSE
  /\ lastPS = NoSign

Next ==
  \/ \E t \in Triggers : RunPlanReview(t)
  \/ ImplRefine
  \/ \E d \in BOOLEAN : (d => DirectImplement) /\ Implement(d)
  \/ \E w \in {"person", "agent"} : SignOff(w)
  \/ \E f \in {"plan", "spec", "tp"} : PersonEdit(f)
  \/ PersonAsksReReview
  \/ Restart

Spec == Init /\ [][Next]_vars

-----------------------------------------------------------------------------
(* Properties, stated over what happened rather than over any variant's rules. *)

Unchanged == rep.has /\ (RepTriple = Cur \/ pAuth = Cur)

\* P1 (#1065 item 1): a run nobody explicitly asked for spends no review round on
\* inputs the last review or a person's acceptance already covered, except to
\* review the refinement an open test-plan BLOCKER is owed.
P1_NoRoundOnUnchanged ==
  [][ (act'[1] = "plan-review" /\ act'[2] = "replay" /\ act'[3] = "review")
        => \/ ~Unchanged
           \/ ("tp" \in rep.blk /\ pAuth # Cur) ]_vars

\* P2 (#1065 item 2): a pass whose only gap is the scan file writes the scan
\* and starts no review.
P2_ScanStartsNoReview ==
  [][ (act'[1] = "plan-review" /\ PassState = "noscan" /\ rep.plan = planV)
        => act'[3] # "review" ]_vars

\* P3 (#1065 item 4): implement does not start past an open BLOCKER unless a
\* person accepted the plan.
P3_BlockerNeedsPerson ==
  [][ (~impl /\ impl') => (rep.blk = {} \/ personSigned) ]_vars

\* P4 (#1065 item 4, stale authority): what lets implement start covers the
\* inputs on disk now: a clean review of them, or a person's acceptance of
\* them made after the last review.
P4_NoStaleAuthority ==
  [][ (~impl /\ impl') => ((rep.blk = {} /\ RepTriple = Cur) \/ pAuth = Cur) ]_vars

\* P4b (#1065 item 4, weaker than P4): a person's sign-off doesn't cover inputs
\* that changed after it. P4 also counts a later review of the same inputs as
\* replacing the sign-off; P4b doesn't.
P4b_SignOffCoversCurrent ==
  [][ (~impl /\ impl') => ((rep.blk = {} /\ RepTriple = Cur) \/ lastPS = Cur) ]_vars

\* P5 (a fix must not strand the run): when nothing waits on a person, the
\* agent always has a move that is not a no-op.
Stranded ==
  /\ ~impl
  /\ rounds < Cap
  /\ rep.blk = {}
  /\ Mode("replay") = "none"
  /\ ~ENABLED ImplRefine
  /\ ~ENABLED Implement(DirectImplement)
P5_NoDeadEnd == []~Stranded
=============================================================================
