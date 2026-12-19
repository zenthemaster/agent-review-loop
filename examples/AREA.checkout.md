# AREA: Checkout
Example record for a small online shop. Every job reads it first.

REVISION: feature/checkout at 4f2a91c
REAL_SIZE: about 40 orders per week, 2 staff, 1 server
SIZE_CHECK: small job, the shop already has a checkout and this changes one step
BAR_EXTRA_LINES: the delivery fee shown must equal the delivery fee charged
REPORTED_LIST: one customer was charged twice after pressing Pay two times
PROMISES (3 to 10, each with the check that proves it):
P1 One order is charged once, even if Pay is pressed twice | EVIDENCE: python -m unittest tests.test_double_pay
P2 The total on screen equals the total charged | EVIDENCE: python -m unittest tests.test_totals
P3 A failed payment leaves the cart as it was | EVIDENCE: python -m unittest tests.test_failed_payment
WEAK_PARTS: payment-retry patches=1 redesigns=0
ROUNDS: 1 of 3 | RESTARTED: no | CLEAN_IN_A_ROW: 0 | ANGLES_RUN: a
OPEN_BLOCKERS: B1 | bar line 1 | press Pay twice within one second | payment-retry | the customer pays twice
TO_VERIFY: none
BACKLOG: BACKLOG.md
INBOX: INBOX.md
INVARIANT_TEST_CMD: python -m unittest tests.test_totals
TEST_CMD: python -m unittest
SAFETY_RULES: test server only, no push, no deploy, never read .env, stop every process you start
NEXT_ACTION: fix B1
