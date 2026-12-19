# AREA: AREA_NAME   (project PROJECT)
Kept by the session that launches the next job. Every job reads it first.
The launcher refuses to start a job if a field is empty or a cap is reached.

REVISION: <branch + commit the next job starts from>
REAL_SIZE: <real numbers: users, orders or requests per week, staff count; every brief carries it>
SIZE_CHECK: <the need, the ready-made options you looked at, and why you build it yourself; or "small job">
BAR_EXTRA_LINES: <project lines, or none>
REPORTED_LIST: <problems a real customer or staff member reported, or none>
PROMISES (3 to 10, each with the check that proves it):
P1 <promise> | EVIDENCE: <test, command or steps>
WEAK_PARTS: <part> patches=<n> redesigns=<0 or 1>
ROUNDS: <n> of 3 | RESTARTED: <no, or yes once> | CLEAN_IN_A_ROW: <n> | ANGLES_RUN: <a,b,c>
OPEN_BLOCKERS: <id | bar line | steps | weak part | who is hurt>
TO_VERIFY: <id | claim | the exact check | who runs it>
BACKLOG: <path, each item with a one-word reason it is below the bar>
INBOX: <path, builder notes waiting to be sorted against the bar>
INVARIANT_TEST_CMD: <command, or "none yet: next job writes it first">
TEST_CMD: <tests for this area>
SAFETY_RULES: <test box only, no push, no deploy, never read .env, close every browser and database you start, ports, time limit>
NEXT_ACTION: <review angle a/b/c, fix, redesign stage 1/2, merge, final check, ask a person>
