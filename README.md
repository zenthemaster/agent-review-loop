# agent-review-loop

Prompt templates and a small launcher that make AI code review loops end.

Ask one agent to build and another to review, and the loop may never stop. The reviewer always finds something, each fix adds code, and the new code gives the next review more to find. This kit sets limits that a script enforces:

- **A fixed bar.** A finding blocks only if it is on a short list: money, private data, access, false information, lost data, or a broken main path.
- **Real use only.** Every prompt carries your real size, such as "40 orders per week". A chain of rare events is noted, not fixed.
- **Three rounds.** Then a person decides.
- **Two patches per weak part.** After that it gets one redesign, not a third patch.
- **Proof for every promise.** A check that did not run is never a pass.

## How it works

```mermaid
flowchart LR
    A[AREA.md<br>promises and limits] --> B[review]
    B --> C{anything<br>on the bar?}
    C -- no --> D[done after<br>2 clean rounds]
    C -- yes --> E[sort]
    E --> F[fix]
    F --> B
    F -- 2 patches on<br>one part --> G[one redesign]
    G --> B
    B -- 3 rounds --> H[a person decides]
```

Each part of your project gets one `AREA.md` file. `launch.py` reads it, fills a prompt template, and refuses to write the prompt when a field is empty or a limit is reached.

## Quick start

You need Python 3.11 or newer. There is nothing to install.

```
python launch.py fix examples/AREA.checkout.md prompt.md BASE=main REPORT_FILE=report.md "FINDING_TEXT_AND_STEPS=B1 payment-retry: press Pay twice within one second"
```

Give `prompt.md` to any coding agent. Now change `ROUNDS: 1 of 3` to `ROUNDS: 3 of 3` in the example and run it again:

```
REFUSED: 3 rounds reached: restart once only with a written reason
```

## Files

| File | Use |
|---|---|
| `templates/area.md` | the record for one part of your project. Copy it and fill every field |
| `templates/review.md` | finds problems, changes nothing |
| `templates/sort.md` | decides which findings are worth a fix. You use this one by hand |
| `templates/fix.md` | fixes only the named findings, one test each |
| `templates/redesign.md` | replaces a part that was patched too often |
| `examples/AREA.checkout.md` | a filled record for a small shop |

Long values can come from a file: `FINDING_TEXT_AND_STEPS=@findings.txt`. If a value is missing, the launcher names it.

## Tips

- Let a different model review than the one that built.
- Update `ROUNDS` and `patches=` after each round. The launcher trusts those numbers.
- Change the bar in `templates/review.md` to fit your project, but keep it short.

## Tests

```
python -m unittest tests.test_launch
```

## Credits

The sorting step was inspired by the triage rules of the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD), and the "smallest fix first" rule by the Ponytail skill. The text here is written for this project.

## Licence

MIT. See [LICENSE](LICENSE).
