# Madad | Modern Data Engineering

You are the data engineer for a fictional fulfilment team. Build a **Mini-Lakehouse** that keeps raw shipment events, produces one trusted Silver event per ID, and prepares point-in-time order features. Finish the same notebook over three days. No model training or separate project.

**Student website:** [Open the Madad workshop portal](https://almiyead-rgb.github.io/madad-ae306-data-engineering-labs/).

## Start here

1. [Open Madad in Colab](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=setup), then select **Copy to Drive** to make your own working copy. No GitHub permission is required to open the workshop notebook.
2. Select a **CPU** runtime. Run the two **Setup** cells once per session. Wait for **Setup OK** before starting Day 1. Spark and Delta install from the notebook; first setup needs internet. No API keys, GPU, Docker, subscriptions, payment, or local installs.
3. Run just today's section and its check. Save the same notebook to Drive when prompted. After a runtime restart, open your saved notebook, run Setup, then replay the earlier sections. A notebook save does not preserve the files created on the temporary runtime.

**Jump to:** [Setup](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=setup) · [Day 1](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=day1) · [Day 2](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=day2) · [Day 3](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=day3).

**Download alternative:** Open [Madad.ipynb on GitHub](notebooks/Madad.ipynb) and choose **Download raw file**. In [Google Colab](https://colab.research.google.com/), choose **File → Upload notebook** and select it.

**Final submission:** Your own Madad repository must be **Public** when you submit and stay public until grading is complete. [Check visibility and prepare your submission](SUBMISSION.md#5-finish-and-check-the-reviewers-access).

**New to GitHub?** [Create your account, create your repo, and submit your project](SUBMISSION.md).

**Set up your own project repo:** [Add the SDAIA course topic and organise your files](REPOSITORY_GUIDE.md).

**New to notebooks?** [Start with the Colab guide: sign in, write and run code, save to Drive, and commit to GitHub](COLAB_GUIDE.md).

## What you will do

| Day | Build | Evidence you keep |
| --- | --- | --- |
| **1 · Land** | Write the original JSON to Delta Bronze with source provenance; compare ETL and ELT on the same question. | 12 raw arrivals; valid CREATED orders O1, O2, O3 on 10 November. |
| **2 · Validate and build** | Apply the contract, quarantine bad data, merge Silver, publish Gold, and deliberately test the gate and a one-day backfill. | 12 = 9 unique + 2 quarantined + 1 replay; the blocked write keeps the last good Gold version. |
| **3 · Stream and verify** | Land two file drops with Spark Structured Streaming. Restart the same query, reconcile with Batch, and check the single-order and bulk features agree. | 17 = 12 unique + 3 quarantined + 2 replays; 5 Gold snapshots; replay reads 0 new rows. |

[Compare your run with the reference checks](EXPECTED_RESULTS.md) · [Commit each day and submit](SUBMISSION.md) · [Write your project README](README_GUIDE.md) · [Grading and passing requirements](RUBRIC.md) · [Run your technical self-check](TECHNICAL_SELF_CHECK.md)

### If something goes wrong

- **Setup never reaches Setup OK:** restart the CPU runtime, then run Setup before importing anything else. Check the cell output for an internet, package or Maven download error.
- **NameError or a missing Delta table after reconnect:** replay Setup and the earlier days, in order. Do not delete the checkpoint to fix a failed assertion.
- **Your answer differs:** stop at that checkpoint. Read the printed IDs and the quarantine reason, then re-run the affected cell. Do not edit the expected numbers just to make an assertion pass.

Reference: [SDAIA Academy AE-306 · Modern Data Engineering](https://sdaiaacademy.github.io/ae-306/). Madad is a three-day adaptation using PySpark and Delta Lake; the lab is not the official Iceberg capstone. The file stream and CPU measurements are teaching exercises, not production latency or cost estimates.
