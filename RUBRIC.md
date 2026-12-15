# Madad: requirements, grading, and passing

This is the grading rubric for the **three-day Madad workshop project**. Submit the same cumulative notebook you built in the labs; there is no separate project. Your trainer evaluates your submitted GitHub version and the evidence you provide. The checks printed in Colab help you verify your work, but they do **not** give your final grade.

## Passing the project and completing the workshop

- **Project pass:** earn **70 out of 100 points or more** on the submitted project. The threshold applies to the actual score, before any rounding for display.
- **Workshop completion:** attend **all three days**, as recorded by the trainer, **and** pass the project. Attendance is checked separately and is not part of the 100 project points.
- A project score of 75 with attendance on two days passes the **project**, but does not complete the **workshop**. Attendance on all three days with a project score of 69 does not meet the workshop completion requirement either.
- Any attendance-only recognition is handled by the training organiser. This page does not set certificate eligibility for a different programme.

## What you submit

Submit the link to **your own GitHub repository**, with the review branch or exact commit if requested, through the channel specified by your trainer. The review version must include:

1. **One cumulative notebook:** `notebooks/Madad.ipynb`, with Setup and all three days, plus your checkpoint notes.
2. **A root README:** your explanation of the problem, architecture, run steps, results and limitations. See [the README guide](README_GUIDE.md).
3. **Your run evidence:** visible notebook outputs or an attached report in your repository, including the deliberate quality-gate failure and recovery, plus the final Day 3 quality report. A screenshot or extra evidence file is not required if the output is available in the notebook. A fixed number copied into the README is not run evidence.
4. **A commit trail and reviewer access:** a meaningful checkpoint commit for each day. Your own GitHub repository must be **Public** at submission and must remain public until grading is complete. Drive or the public starter notebook link alone is not a submission. Either saving from Colab or manually uploading to GitHub is acceptable; [see the submission guide](SUBMISSION.md).

Use only the supplied synthetic data for the scored run. Do not include real records, personal data, credentials or temporary runtime folders. No GPU, paid service, external broker, production deployment, separate presentation, or model training is required.

## Technical requirements — 80 points

| Section | What earns the points | Points |
| --- | --- | ---: |
| **Day 1 · Land the data** | A Delta Bronze table preserves raw payloads and source-file provenance **(5)**. The initial source and Bronze reconcile at 12 arrivals **(5)**. The ETL and ELT paths agree on the independently checked orders O1, O2 and O3 for the sample date **(5)**. | **15** |
| **Day 2 · Validate and publish** | Guard the contract and record specific quarantine reasons **(6)**. Produce unique Silver events and keep an exact replay separate from valid events **(6)**. Produce Gold at one row per eligible order and snapshot, without join multiplication **(5)**. Prove that records on or after the 09:00 UTC cutoff are excluded: both event time and arrival time must be strictly before it **(7)**. Show the intentional bad batch is rejected without changing Gold, then verify the affected-day backfill and that the other day stays unchanged **(6)**. | **30** |
| **Day 3 · Stream and reconcile** | Land the two new file drops using Spark Structured Streaming and the notebook's checkpoint **(8)**. Rerun on the same checkpoint and show zero new arrivals from previously read files **(5)**. Reconcile Batch and Streaming on event keys and Gold values, not counts alone **(6)**. Show bulk and single-order features agree at the same cutoff and provide the quality report: 17 raw = 12 unique + 3 quarantined + 2 exact replays, with 5 final Gold rows **(6)**. | **25** |
| **Reproducibility and understanding** | The submitted notebook runs from Setup through Day 3 in a fresh Colab CPU session using its documented run order **(6)**. Your own notes correctly explain why A16 is not a second Silver event **(2)** and why late event E15 is present in Silver but excluded from the 09:00 Gold snapshot **(2)**. | **10** |
| | **Technical subtotal** | **80** |

Use [Expected results](EXPECTED_RESULTS.md) to compare your run. The deliberate **delivery_before_shipment: O1** message is expected in the negative test. It earns evidence of a working gate only if the notebook catches it and verifies that Gold stayed unchanged before recovery.

## Administrative requirements — 20 points

| Section | What earns the points | Points |
| --- | --- | ---: |
| **README** | Explain the business problem, user and scope **(2)**; describe the layers and provide a clean run path **(3)**; report your observed checks with clear evidence links or cell references and state limitations **(3)**. | **8** |
| **GitHub progress history** | One meaningful committed checkpoint per day in your own repo, all updating the same project notebook. **2 points per day**; it does not matter whether you used Colab or uploaded manually. | **6** |
| **Submission and repository** | Submit the correct repository or commit and identify the review version **(2)**; put the cumulative notebook and root README in the required locations **(2)**; keep the repository **Public** so the trainer can open the submitted version without a sign-in or invitation **(2)**. | **6** |
| | **Administrative subtotal** | **20** |
| | **Final project score** | **100** |

## How points are awarded

Each parenthesised item or per-day checkpoint is scored separately. You earn **full points** when the evidence meets that item, **half** when there is useful but incomplete evidence, and **zero** when it is absent, incorrect, or cannot be demonstrated. Unaffected items can still earn points even if one step fails. If your link is inaccessible, the evidence cannot be reviewed until access is resolved through the trainer; it is not an automatic project pass or an automatic grade for work the trainer has not reviewed.

Before submitting, open the GitHub link in a signed-out or private browser window, check that the review branch is publicly accessible, and make sure the numbers in your README match the notebook you actually committed.
