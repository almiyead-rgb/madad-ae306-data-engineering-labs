# Madad technical self-check

The **r2** checker is the last code cell in the [Madad notebook in Colab](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=selfcheck). It checks your **live project state** after Day 3 and shows where to look if a technical result is missing or wrong. It does not repair your notebook, write to your project tables, inspect your GitHub submission, or assign the final grade. No additional package, account, or API key is needed.

## Run and attach your report

### 1. Finish your own Day 3 run

1. Open **your editable Madad.ipynb in Drive**, not the course notebook as your working copy. Connect to a Colab **CPU** runtime.
2. Run **Setup → Day 1 → Day 2 → Day 3**, in that order, if the runtime is new or was reset. In an existing session, make sure your latest fixes and their dependent cells have run. If you changed an earlier cell, run the affected section and the downstream sections, including Day 3 reconciliation.
3. Wait for the Day 3 reconciliation to finish and display its quality report. An old visible output is not proof that the tables are still live. If Day 3 stopped, fix the first error before expecting a score.

### 2. Run the r2 code cell

1. Scroll to **Technical self-check • After Day 3** at the bottom of your notebook. Click the **▶** next to the Python cell, and wait until the report appears after the progress messages.
2. Check the report heading for **Checker revision: 2026-12-15 r2**. If your Drive copy has an older checker or no checker, open [MADAD_SELF_CHECK.py](MADAD_SELF_CHECK.py), click **Raw**, and copy the complete Python file. Replace **only the old checker cell**, or add **one Code cell** at the bottom if it is missing. Paste and run it. Do not replace your notebook, remove your lab cells, or paste the Python into a Text cell.
3. If the first line says **not scored**, the live session is missing part of the final Day 3 state. Read the missing items in the report. Rebuild the lab state if necessary, then rerun the checker in that same session.

### 3. Read, fix, rerun, and submit

1. Read the point subtotal and the individual check IDs. For every item that is not **PASS**, read the probe detail and the **Where** and **How to fix** lines. Go to that project cell, not the checker, to correct your work.
2. Re-run the changed cell and any cells that use its results. For Day 3, reuse your existing checkpoint in the same runtime; do not delete it to make a check pass. After a runtime reset, rebuild from Setup. Re-run the checker and compare the new report.
3. Copy the **printed report starting at the line beginning # Madad technical self-check**. Copy the report, not the checker source or the progress output above it. Choose **+ Text** below the checker, paste the report into this last Text cell, and render it.
4. Keep **one current report**. Do not edit the generated points or copy another student's report. If you change your work, replace the old report with a fresh one. Save in Drive, then [commit your notebook to your own GitHub repository](SUBMISSION.md). A Drive save alone does not update your GitHub submission.

## Exactly what it measures

These are the named checks in r2. The checker reads Delta tables, source records and stream logs, and reruns selected feature and quality checks. It does not accept a number copied into a Text cell as evidence.

| Check | Automatic points | Exactly what it compares | Go here first if it fails |
| --- | ---: | --- | --- |
| **T1.1 · Bronze payload and provenance** | 5 | The initial JSON payloads in Bronze match the source text. Bronze rows carry a non-empty payload and source filename. | **Day 1 → fixture:** keep the original JSON text and the **source_file** value. Do not clean away raw rows. |
| **T1.2 · Arrival reconciliation** | 5 | The initial file has **12** lines, and **12** Bronze arrivals carry the initial filename. The later streaming arrivals are not counted in this Day 1 total. | **Day 1 → fixture:** check for duplicate writes, skipped input, or the wrong source file. |
| **T1.3 · ETL and ELT comparison** | 5 | The saved ETL result and the live ELT result each return **O1, O2 and O3**, once each. | **Day 1 → query:** apply the same date and valid CREATED filters, then count distinct orders. |
| **T2.1 · Quarantine causes** | 6 | The final quarantine contains exactly **A11 missing_key**, **A12 unknown_event_type**, and **A17 unknown_warehouse**, with one entry per rejected arrival. | **Day 2 → contract**, then **Day 3 → reconcile:** keep one rejected arrival and its correct reason. |
| **T2.2 · Silver uniqueness and replay audit** | 6 | Silver contains the **12 expected event IDs**, once each. **A10 and A16** appear once each in the replay audit with the reason **exact_replay**. | **Day 2 → contract:** merge by event ID and retain the first valid arrival. Treat a resend as a replay, not a new event. |
| **T2.3 · Gold grain and warehouse join** | 5 | The five expected date-and-order snapshots each appear once and have their expected warehouse labels, without join multiplication. | **Day 2 → gold:** check the key and warehouse dimension before joining. |
| **T2.4 · As-of cutoff** | 7 | The **stored Gold timestamps** are **09:00 UTC** on their snapshot dates. The live feature result is checked against known answers at both **09:00** and **11:00**, including the event that arrived exactly at 09:00 and the late event. | **Day 2 → gold:** make both event time and arrival time strictly earlier than the cutoff, and store the actual cutoff in Gold. |
| **T2.5 · Contract failure and backfill** | 6 | A valid input passes the contract; a controlled delivery-before-shipment input is rejected for **O1**. Delta history shows the next write was scoped to the affected date, and the previous and recovered Gold rows match on the checked fields. | **Day 2 → failtest:** confirm the failure is intentional, then rerun the targeted recovery and compare the versions. |
| **T3.1 · Streaming writes and checkpoint** | 8 | Bronze contains **2** and **3** rows from the two new files. The **same query ID and committed batches** in your checkpoint match the two Bronze Delta streaming writes of 2 and 3 rows. The presence of a checkpoint folder alone is not enough. | **Day 3 → watch:** read both files using the stream and retain the actual checkpoint used for those Bronze writes. |
| **T3.3 · Batch/Streaming reconciliation** | 6 | The live Silver keys and selected canonical values match the independent batch result. The checked Gold values match both that batch result and the five independently known snapshots. | **Day 3 → reconcile:** compare keys and values, not only counts. Confirm both input paths use the same complete file set. |
| **T3.4 · Feature parity and run report** | 6 | Single-order and bulk features match for the checked orders and dates. **run_report.json** agrees with the live totals: **17 raw = 12 unique + 3 quarantined + 2 replays** and **5 Gold snapshots**; both comparison flags are true. | **Day 3 → reconcile:** use the same feature definition and regenerate the report from the live run. |

The automatic subtotal is **15 for Day 1 + 30 for Day 2 + 20 for Day 3 = 65 points**.

## How to read the report

Each scored item has two probes. **PASS** means both probes passed and earned the item's full points. **PARTIAL** means one probe passed, and the item gets half its points; check the detail for the other probe. **FIX** means neither probe passed and at least one detected a mismatch. **NOT VERIFIED** means neither probe could confirm the item and no mismatch was established. A check that could not run does not prove your code is wrong, but it does not establish points for that probe.

For example, if **T2.4** says **PARTIAL (3.5/7)** because the 09:00 feature values are right but your saved Gold timestamp is wrong, correct the actual timestamp in the Gold stage and regenerate the downstream results. Do not change 3.5 to 7 in the report.

## What is not automatically graded

The [full grading rubric](RUBRIC.md) sets **80 technical points + 20 administrative points**. The checker covers **65 technical points**. Your trainer reviews the remaining **15 technical points**:

| Evidence for your trainer | Points |
| --- | ---: |
| Show a replay with the same checkpoint that reads zero new rows and does not grow Bronze (T3.2). | 5 |
| Show the submitted notebook runs from Setup through Day 3 in a fresh Colab CPU session. | 6 |
| Explain why A16 is not a second Silver event. | 2 |
| Explain why E15 is excluded at the 09:00 cutoff. | 2 |

The checker does not grade the README, commit history, reviewer access, or attendance. **65/65 means that all automatic probes passed; it is neither 65/100 nor 80/80, and is not a pass decision.** Your report belongs with your original stage explanations and project evidence, not in place of them.
