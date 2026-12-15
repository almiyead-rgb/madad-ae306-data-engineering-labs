# GitHub topic and repository architecture for Madad

Use your **own** Madad repository and the branch you plan to submit. You can do everything in the browser. This guide does not add a deliverable. Your final repository must be **Public** at submission and stay public until grading is complete.

## 1. Add the SDAIA course topic

1. Sign in to GitHub. Open your Madad repository and select **Code**. Check that your username appears before the repository name.
2. Find **About** on the right and select its gear icon (**Edit repository metadata**). If you cannot see it, use a desktop browser and check that you own the repository or have admin access.
3. In **Topics**, type `sdaia-ae306` in lowercase, with the hyphen and without `@` or `#`. Select the matching suggestion if shown, or press **Enter** to add the new topic. You can also add `data-engineering`, `pyspark`, and `delta-lake` if useful.
4. Select **Save changes**. Back on **Code**, check that `sdaia-ae306` appears under **About** as a clickable label.

A GitHub **topic** labels the repository. It does not tag a person, create a Git release tag, give anyone access, or serve as submission. Topic names can be public even when your repository is private, so never put your name, student number, or other private information in a topic.

### Credit the source in your README

Open the root **README.md**, select the pencil icon, and add a short reference to [SDAIA Academy AE-306](https://sdaiaacademy.github.io/ae-306/) and the [Madad lab repository](https://github.com/almiyead-rgb/madad-ae306-data-engineering-labs). Explain in your own words that you built a Madad workshop implementation based on the Academy reference. The topic alone is not a source citation. You do not need to mention an account with `@` or contact the Academy. For grading, follow the trainer’s submission route and send your public project link. No reviewer invitation is required.

[GitHub Docs: repository topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)

## 2. Organise the files in your repository

1. On **Code**, select your submission branch (usually **main**). The first thing your reviewer should find is **README.md** at the root.
2. Keep one project notebook at **notebooks/Madad.ipynb**. From your working Colab copy, select **File → Save a copy in GitHub**, choose your repository and branch, and enter the full path `notebooks/Madad.ipynb`. Use this same path every day. A Drive save does not create a GitHub commit.
3. For a manual upload, [follow the browser upload steps](SUBMISSION.md#3-save-your-first-notebook-commit). Upload inside **notebooks/**, not at the root. Open the uploaded notebook on GitHub and check its latest commit.
4. Use **README.md** to explain both the repository layout and the pipeline in your own words. You can keep that entire explanation in the README. If you need more room, a separate **docs/architecture.md** is optional: from the repository root choose **Add file → Create new file**, enter that full path, write your explanation, use **Preview**, then **Commit changes** on your submission branch. Link that file from the README. A slash in the file name creates the folder as part of the commit.
5. Keep your final technical self-check in the last Text cell of the notebook. If your notebook outputs already show your evidence, link to the notebook or name the cells in the README. Put extra evidence in **evidence/** only if it helps a reviewer, for example a saved non-sensitive **run_report.json**. Do not upload generated tables, `_delta_log`, raw data directories, Spark checkpoints, credentials, or real records. You do not need one notebook per day or separate folders for Bronze, Silver, and Gold.

## 3. Explain the data pipeline in your own words

In your README (or the optional architecture page), trace one event from source to output:

- **Source and ingestion:** Identify the synthetic order events and explain how the initial batch and the two later file drops get into the pipeline. Name PySpark as the compute engine and Delta Lake as the table storage layer. Both run in the training environment; you are not deploying a cloud service.
- **Bronze:** State what you preserved from the source and how the source-file information lets you trace an arrival.
- **Silver and quarantine:** Explain how you validate events, set aside bad records with a reason, and avoid adding the same event twice. Use your own explanation of why A16 does not add a new Silver event.
- **Gold:** State what one output row represents and why both event time and arrival time must be strictly before the 09:00 UTC cutoff. Explain why late event E15 can be present in Silver but absent from that Gold snapshot. Name the intended consumer: a downstream analyst or future ML feature pipeline. No model training is required.
- **Reliability:** Explain what the streaming checkpoint remembers and what you observed when you restarted with the same checkpoint. Describe how the quality gate protected Gold and how you verified the targeted backfill and the batch/stream comparison. Point to outputs you actually produced.

A short flow written in plain text is enough. A diagram is optional. The repository layout tells the reviewer **where to find the work**; the data architecture explains **how the work runs**.

## 4. Check before you submit

- Open the README and `notebooks/Madad.ipynb` on the review branch. Open every file link you added and check that your final report is visible in the notebook.
- Use **History** to confirm your three daily checkpoint commits. Check that the results you describe match the submitted notebook.
- Confirm your repository is **Public** and the submitted version opens while signed out, as described in the [submission guide](SUBMISSION.md#5-finish-and-check-the-reviewers-access). Keep it public through grading. Submit your own repository URL and the branch or commit if requested.

[GitHub Docs: creating files and subdirectories](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files) · [Madad grading requirements](RUBRIC.md)
