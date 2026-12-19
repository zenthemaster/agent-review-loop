SORT THE FINDINGS before any fix job. A person or a coordinating agent fills this
in by hand. launch.py does not need it.

Real size: copy REAL_SIZE from AREA_FILE.
Findings on bar lines 1 to 3 (money, customer data, access) that come from real
misuse always stay in. Rules 3 and 4 never remove them.

1. Ignore the severity label from the reviewer. Judge each finding against THE BAR.
2. Open the cited file and line. Follow the callers and the guards until you can say
   whether the bad result really happens.
3. Code that stops with a clear error on a case nobody has seen is correct. It is not
   a finding.
4. If the only fix is a new branch for a state nobody has seen, do not fix it now.
   Put it in BACKLOG with the reason.
5. A finding judged in an earlier round keeps that verdict, unless the code changed.

Output for each finding: ID | KEEP (bar line) or OUT (rule number and one reason).
