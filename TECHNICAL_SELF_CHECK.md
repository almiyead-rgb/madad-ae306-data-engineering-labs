# Madad technical self-check

Run this check **in your own Madad notebook**, after Day 3 finishes and prints its quality report. It reads the actual tables, versions, checkpoint evidence and computation in your current CPU runtime. It does not read GitHub or regrade a notebook someone else uploads. It should not overwrite your project tables or require extra libraries or accounts.

## Run and attach your report

1. Open the Drive copy of the notebook you will submit. If your CPU runtime reset, run **Setup → Day 1 → Day 2 → Day 3** in order. Make sure the Day 3 reconciliation cell completed. An old visible output is not a live session.
2. Go to the final **Technical self-check • After Day 3** section and run its code cell. If your Drive copy has no checker or your report does not show **Checker revision: 2026-12-15 r2**, open [the checker code](MADAD_SELF_CHECK.py), use **Raw** to copy the complete Python file, add **one Code cell** at the bottom of your existing project (or replace only the old checker cell), and paste and run it. You do not need to replace your notebook or copy earlier labs again.
3. Read the report below the cell. **PASS** means the evidence met that check. **PARTIAL** means one of its two probes passed. **FIX** points to missing or different project results. **NOT VERIFIED** means a probe lacked evidence or could not run; it does not establish a defect. Use **Where** and **How to fix** to find the relevant day and cell. Correct your work and rerun the affected project cells, then rerun the checker.
4. Once you have your final report, copy the **printed report** starting at **# Madad technical self-check**, not the Python code or the progress lines above it. Press **+ Text** and paste the report into **one text cell at the very end of your notebook**, below the checker. Keep the report as printed; if you fix something, generate and replace it instead of editing its scores. Save your Drive copy, then commit the updated notebook to GitHub. [See the submission steps](SUBMISSION.md).

## What the score means

The [approved project rubric](RUBRIC.md) has 80 technical points. **The checker can establish 65 of these from runtime evidence.** The other **15 technical points** need your trainer to check the following evidence:

| Evidence you provide | Points reserved for the trainer |
| --- | ---: |
| Show the actual zero-new-row replay on the same checkpoint, with no Bronze growth | 5 |
| Show the submitted notebook runs from a fresh Colab CPU session | 6 |
| Explain in your own words why A16 is not a second Silver event and why E15 is excluded at 09:00 | 4 |

For example, **65/65** in the automatic section means all automated checks passed. It is **not** a project grade of 65/100 or 80/80, and it does not determine pass or fail. The trainer applies the full rubric, including the 20 administrative points, and verifies attendance separately. Keep both the report and your stage explanations; the report is not a substitute for your own analysis.
