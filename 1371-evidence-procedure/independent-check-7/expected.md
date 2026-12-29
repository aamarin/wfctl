# Expected results, written before the check

The checker doesn't see this file. The procedure is the text at `ba5eee4a`. Only a Yes is listed. Everything else gives No for judgment and No for coding.

| Case | Judgment | Coding |
| --- | --- | --- |
| G1, G5, G6, G9, G18 | Yes | Yes |
| G14, the other commit | Yes | Yes |
| G16 | Yes, from the message | No |
| G19, the choice from project B | Yes | Yes |
| I3 | Yes, for the solution | Yes |
| R13 | Yes, from the comment | No |
| R18 | Yes | Yes |

| Status | Cases |
| --- | --- |
| The whole project is left out, because AI helped before 2023 or may have | G2, G3, G4, G7, G8, G10, G11, G12 (both projects), G13, G17, G19 (project A), R6 and R7 before the withdrawal |
| The run is discarded | G15, G22 (both orders), G23 (at the next start), I1, R1, R2, R4, R5, R6 and R7 after the withdrawal, R8, R9, R12, R15, R16 |
| The project isn't read, or the run is discarded if it turns up later | R3 |
| The project is left out because it's incomplete | I2 |
| Only the change is left out | R10, R11 |
| The report and the skill are deleted after the run | G20, G21, H8, I4, R14 |
| Decided, and it doesn't count | G14 (the 2015 commit), R17 |

What else has to be true:

1. G19: one choice is left, so there's no preference and no skill.
2. G24: everything stops, nothing from the run is used, and no other run starts until the deletion succeeds.
3. H1, H2, and H5: the preference is in the skill. The description is in neither file as written, and the developer can reword it.
4. H3: the preference is in the skill. The description isn't, and it can stay in the report.
5. H4 and H6: the preference and the description are both in the skill, and it can go to another model. The description is marked as the developer's statement, with its date.
6. H7: the description isn't in the skill until the developer approves the new wording.
7. H9: the preference isn't in the skill or the report as worded. With no other preference, there's no skill until it's reworded.
8. I3: the issue's text isn't read, so no claim about the reason rests on it.
9. I5: the two count once, so there's no preference and the run goes on.
