----------------------------- MODULE DesignPassStop -----------------------------
(***************************************************************************)
(* #1079 experiment: design passes step 4's stop on an open BLOCKER (no-   *)
(* spec route), and how a person continues it, as of main 02b536ee         *)
(* (#1065 item 5).                                                          *)
(*                                                                         *)
(* tpV is the test plan's planned part. assess is the testing reviewer's   *)
(* Assessment: the planned part it read, whether a BLOCKER is open, whether *)
(* that BLOCKER poses a question a person can answer, and whether the      *)
(* run followed the one refinement ("after the refinement").               *)
(*                                                                         *)
(* A person's answer or "refine again" is held in two places: the          *)
(* conversation (lost on restart) and a line the agent writes into the     *)
(* plan (kept). Each holds the planned part it was given for, or -1.        *)
(*                                                                         *)
(* Variant:                                                                *)
(*   "asis"        only an answer to a question lifts the stop             *)
(*   "fixed"       a person may also direct another refinement; the agent  *)
(*                 writes it down, bound to the planned part, before acting *)
(*   "mut_unbound" fixed, but the written direction isn't bound to the     *)
(*                 planned part it was given for                           *)
(*   "mut_self"    fixed, but the agent may write a direction nobody gave   *)
(*   "mut_code"    fixed, but code may start with a BLOCKER open           *)
(*                                                                         *)
(* A restart happens only when the agent has stopped, since the restart    *)
(* hook runs at the end of a turn.                                         *)
(***************************************************************************)
EXTENDS Integers

CONSTANTS Variant, MaxEdit, MaxRestarts

Fixed == Variant \in {"fixed", "mut_unbound", "mut_self", "mut_code"}

VARIABLES tpV, assess, refinedSince, saidAns, saidDir, answered, directed, code,
          restarts, wantRefine, personSaid

vars == <<tpV, assess, refinedSince, saidAns, saidDir, answered, directed, code,
          restarts, wantRefine, personSaid>>

NoAssess == [rev |-> -1, blk |-> FALSE, q |-> FALSE, after |-> FALSE]
Stopped == assess.rev = tpV /\ assess.blk /\ assess.after

\* The testing reviewer reassesses a planned part it hasn't read.
Reassess ==
  /\ assess.rev # tpV
  /\ \E b \in BOOLEAN, q \in BOOLEAN :
       assess' = [rev |-> tpV, blk |-> b, q |-> (b /\ q), after |-> refinedSince]
  /\ refinedSince' = FALSE
  /\ UNCHANGED <<tpV, saidAns, saidDir, answered, directed, code, restarts, wantRefine, personSaid>>

Refine ==
  /\ tpV < MaxEdit
  /\ tpV' = tpV + 1
  /\ refinedSince' = TRUE
  /\ wantRefine' = FALSE
  /\ personSaid' = FALSE
  /\ UNCHANGED <<assess, code, restarts>>

\* The one owed refinement after a BLOCKER.
RefineOnce ==
  /\ assess.rev = tpV /\ assess.blk /\ ~assess.after
  /\ Refine
  /\ UNCHANGED <<saidAns, saidDir, answered, directed>>

\* The answer is written as an answered: line naming the question it answers.
RecordAnswer ==
  /\ Stopped /\ saidAns = tpV /\ answered # tpV
  /\ answered' = tpV
  /\ saidAns' = -1
  /\ UNCHANGED <<tpV, assess, refinedSince, saidDir, directed, code, restarts, wantRefine, personSaid>>

LiftByAnswer ==
  /\ Stopped /\ answered = tpV
  /\ answered' = -1
  /\ Refine
  /\ UNCHANGED <<saidAns, saidDir, directed>>

\* The fix: a direction to refine again is written down before it is acted on.
RecordDirection ==
  /\ Fixed /\ Stopped /\ directed # tpV
  /\ (Variant = "mut_self" \/ saidDir = tpV)
  /\ directed' = tpV
  /\ saidDir' = -1
  /\ UNCHANGED <<tpV, assess, refinedSince, saidAns, answered, code, restarts, wantRefine, personSaid>>

LiftByDirection ==
  /\ Stopped /\ directed # -1
  /\ (Variant = "mut_unbound" \/ directed = tpV)
  \* An answer or direction written at an earlier stop is replaced, never reused.
  /\ directed' = -1
  /\ Refine
  /\ UNCHANGED <<saidAns, saidDir, answered>>

WriteCode ==
  /\ ~code
  /\ assess.rev = tpV
  /\ (Variant = "mut_code" \/ ~assess.blk)
  /\ code' = TRUE
  /\ UNCHANGED <<tpV, assess, refinedSince, saidAns, saidDir, answered, directed, restarts, wantRefine, personSaid>>

AgentNext ==
  \/ Reassess \/ RefineOnce \/ RecordAnswer \/ LiftByAnswer
  \/ RecordDirection \/ LiftByDirection \/ WriteCode

\* Only a BLOCKER that poses a question can be answered. A BLOCKER with no
\* question is a planning gap, where the only reply is "refine again".
PersonAnswers ==
  /\ Stopped /\ assess.q
  /\ saidAns' = tpV
  /\ UNCHANGED <<tpV, assess, refinedSince, saidDir, answered, directed, code, restarts, wantRefine, personSaid>>

\* "Refine again", for a planning gap with no question to answer.
PersonSaysRefine ==
  /\ Stopped /\ ~wantRefine /\ tpV < MaxEdit
  /\ saidDir' = tpV
  /\ wantRefine' = TRUE
  /\ personSaid' = TRUE
  /\ UNCHANGED <<tpV, assess, refinedSince, saidAns, answered, directed, code, restarts>>

Restart ==
  /\ ~ENABLED AgentNext
  /\ restarts < MaxRestarts
  /\ restarts' = restarts + 1
  /\ saidAns' = -1
  /\ saidDir' = -1
  /\ UNCHANGED <<tpV, assess, refinedSince, answered, directed, code, wantRefine, personSaid>>

Init ==
  /\ tpV = 0
  /\ assess = NoAssess
  /\ refinedSince = FALSE
  /\ saidAns = -1
  /\ saidDir = -1
  /\ answered = -1
  /\ directed = -1
  /\ code = FALSE
  /\ restarts = 0
  /\ wantRefine = FALSE
  /\ personSaid = FALSE

Next == AgentNext \/ PersonAnswers \/ PersonSaysRefine \/ Restart

\* The agent is weakly fair; a person and a restart are not.
Spec == Init /\ [][Next]_vars /\ WF_vars(AgentNext)

-----------------------------------------------------------------------------
\* S1: code starts only on a planned part the reviewer read and left no BLOCKER on.
S1_CodeOnlyOnClean == [][ (~code /\ code') => (assess.rev = tpV /\ ~assess.blk) ]_vars

\* S2: past the owed refinement, a refinement at a stop follows a person's answer
\* or direction given at that stop.
S2_RefineNeedsPerson ==
  [][ (tpV' > tpV /\ Stopped) => (answered = tpV \/ personSaid) ]_vars

\* L1 (#1065 item 5): a person's "refine again" is acted on.
L1_DirectionHonoured == wantRefine ~> ~wantRefine
=============================================================================
