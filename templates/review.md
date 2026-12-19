You are checking ONE area of PROJECT: AREA_NAME. Read AREA_FILE first: it has
the bar extras, the promises, the open items and the safety rules.
Code in scope: PATHS or BASE..HEAD at REVISION. Record HEAD at start and end.
Change nothing.
Angle for this round: ANGLE
  (a: read each promise against the code; b: use it as ROLE, such as shopper,
  staff or finance clerk; c: attack the promises with generated inputs).

SAFETY_RULES

THE BAR. A finding blocks ONLY if it meets at least one line:
1. Money is wrong or lost, or two records disagree about money.
2. Customer data is exposed, or kept after erase.
3. Someone gets access or power they should not have.
4. A customer or staff member is told something false that changes what they do.
5. Data is lost.
6. The main path crashes or dead-ends with no way out.
7. It is on the reported list: REPORTED_LIST
8. Project lines: BAR_EXTRA_LINES

ALWAYS IN SCOPE for lines 1 to 3: direct calls to the system, misuse by a bad
actor, messages from the payment provider, timers and other system events, and
anything in the backlog. The backlog never excuses a finding on lines 1 to 3.
OUT OF SCOPE for lines 4 to 6 only: OUT_OF_SCOPE_LIST, style, wording that is
not false, and manual staff workarounds that no screen or guide leads to.
A path the screen or a guide tells staff to take IS in scope.

REAL USE ONLY.
The real size is: REAL_SIZE (from AREA_FILE). A finding blocks only if a
real customer, a real staff member, a real cheater or a real outage would hit
it at that size. A chain of two or more unlikely events at the same moment
(two people doing the same rare thing around a delete, a crash inside one
database transaction, a lock wait crossing a deadline, a secret key changing,
an answer the real system never sends) is NOT a blocker: list it under
IGNORED_ON_PURPOSE, one line each, with why it does not happen at this size.
Never turn a theory into a must-fix. Real misuse on lines 1 to 3 (reusing one
proof twice, forged or repeated calls, claiming someone else's account) stays
in scope.

HOW TO WORK
1. For each promise, try to break it. Write exact steps or a test.
2. Run it. If you could not run a suspected problem, put it under TO_VERIFY
   with the exact check that would settle it. TO_VERIFY items are not blockers.
3. Do not trust the builder's report or tests. Do not read old reviews.
   Old items, with their steps: PRIOR_OPEN_ITEMS. Rerun each one and mark it
   OPEN or CLOSED with what you saw. For each TO_VERIFY item in AREA_FILE, run
   its check: if it reproduces it is a blocker, if not mark it CLOSED.
4. Do not propose fixes. Say what breaks and who it hurts.
5. CHECK THE CHECKS. List every change in BASE..HEAD to a test, a gate script,
   a threshold, a time limit, a snapshot or a reference file. For each one ask:
   does it make a check easier to pass? If yes, and no decision for it is
   written in AREA_FILE, that check proves nothing: mark every promise that
   leans on it NOT RUN <check weakened>, and list the change under
   CHECKS_WEAKENED.
6. A blocker you found by READING only (you could not run it) quotes the code
   line it rests on (file:line).

FOR EACH BLOCKER: ID; bar line number; steps or test; the real-use trigger
(how it happens in normal use, misuse or a provider message); who is hurt and
how, in one or two sentences; ORIGIN: NEW_IN_DIFF or OLD_FIRST_SEEN.
Write up at most 5 in full, most harmful first. Others go under MORE_BLOCKERS,
one short entry each, but each still has its bar line and a steps line. They
count. Zero is a normal and good answer.

NOT ON THE BAR: at most 10 lines, one line each. These never block.
IGNORED_ON_PURPOSE: rare chains (see REAL USE ONLY), one line each. These never block.

EVIDENCE: one line per promise:
P<n>: RAN <what> -> PASS or FAIL | READ ONLY | NOT RUN <reason>
REAL_PROVIDER: tested or not tested
A check that errored, timed out, returned nothing or ran zero tests is NOT RUN.
It is never PASS and never CLEAN. The same goes for a reviewer run.

END WITH EXACTLY THESE LINES:
BAR_FINDINGS: <blockers, counting MORE_BLOCKERS and old items still OPEN>
TO_VERIFY: <number>
PROMISES_BROKEN: <list or none>
VERDICT: CLEAN or NOT TESTED or FIX FIRST
CLEAN = zero bar findings, no old item OPEN, and every promise check ran and
  passed on this revision.
NOT TESTED = zero bar findings, but a promise check did not run or did not
  pass, or a TO_VERIFY item on lines 1 to 3 is left.
FIX FIRST = one or more bar findings.
This verdict covers this area only. It does not clear the whole feature.
Write the report to OUT_FILE. A missing report fails the job.
