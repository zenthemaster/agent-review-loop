You are fixing ONLY these findings in AREA_NAME. Read AREA_FILE first.
FINDING_TEXT_AND_STEPS
(each with its ID, bar line, steps and weak part)

SAFETY_RULES

First repeat each one with its steps. If you cannot, say so and do not change
code for it. The coordinator moves it to TO_VERIFY; that is not a failure.
Do NOT fix anything else. Write other problems you notice to INBOX_FILE, one
line each with steps. The coordinator sorts them; you do not decide if they block.

RULES
- If INVARIANT_TEST_CMD is "none yet", first write invariant tests for the
  promises in AREA_FILE, in one commit, before any fix.
- One finding, one commit, one test that FAILS on BASE for the right reason
  and passes on HEAD.
- Small, local changes only.
- Before you edit, grep every caller of the function you touch. Fix the cause
  once, in the shared code, not at one call site.
- Never weaken or delete an existing test, gate script, threshold or reference
  file to get green. If a test itself asserts the bug, say so in REPORT_FILE
  and change only that assertion. Any other doubt about a check: INBOX_FILE.
- SMALLEST FIX FIRST. Read the code, then ask in this order: can we fix it without
  new code? Does the project already have a function for it? Does the language or an
  installed package do it? Only then write new code, as little as possible. Keep every
  check, error path, security rule and accessibility feature. If you leave a known
  limit, mark it in a comment and list it in REPORT_FILE under "risks".
- Patch counts per weak part are in AREA_FILE. If a finding's weak part has 2
  or more patches, or the fix would add a new state or a new branch to a state
  machine, STOP for that finding. Do not patch it. Write
  REDESIGN_NEEDED: <weak part> and why, and go to the next finding.
- Run INVARIANT_TEST_CMD and TEST_CMD.
- Never give a verdict such as "ready" or "looks right". Return the commit, the
  proof files and the test output. The reviewer decides.

REPORT_FILE lists for each finding: fixed, not repeated or redesign needed;
the commit; the test name; any risk in the change; anything still open.
End with exactly: FIXED: n  NOT_REPEATED: n  REDESIGN: n
