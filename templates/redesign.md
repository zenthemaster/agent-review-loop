Redesign ONE weak part: WEAK_PART in AREA_NAME. Read AREA_FILE first.
It was patched PATCH_COUNT times. This is its only redesign.
Open findings it must close, with steps: FINDING_TEXT_AND_STEPS
Promises it must keep: in AREA_FILE.
SAFETY_RULES

STAGE 1 (write the table, then end your turn; no code):
Write STATE_TABLE_FILE: the states and the REAL events, and the one correct
result for each pair. Use as few states as you can. REAL USE ONLY:
the real size is REAL_SIZE; a row exists only for something a
real customer, staff member, cheater or outage produces at that size. Rare
chains of unlikely events go under "ignored on purpose", one line each, no
design. Keep related writes in one transaction instead of designing for
crashes inside it. Aim: about 2 pages, buildable in one job of about 2 hours.
Map every state that exists in real data today to a new state. Mark each row
that is a money or business choice NEEDS_DECISION, with one plain-English question.
A different AI model checks the table against the open findings' steps, with
the same REAL USE ONLY rule (it accepts the "ignored on purpose" list unless an
item truly happens at this size), and the NEEDS_DECISION rows go to a person who can decide,
before stage 2.

STAGE 2 (a new job, after the table is approved):
1. All decisions for this weak part go in one place. Remove the old patches
   it replaces.
2. One test per table row, one per open finding's steps, one that maps old
   rows to new states, plus INVARIANT_TEST_CMD and TEST_CMD.
3. Do not touch other areas or add features.
4. REPORT_FILE lists each finding as closed or open, what was removed, and
   any risk.
This build goes to a fresh review with the review prompt. If that review still
finds blockers in this weak part, it goes to a person, on hold. There is no
second automatic redesign.
