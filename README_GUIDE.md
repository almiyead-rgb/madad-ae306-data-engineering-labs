# Write your own project README

Your README is the first page your reviewer sees. It should explain **what you built, how to run it, and how you know it works** without asking someone to open every notebook cell. Write it in your own words in your own GitHub repository. The course README is a guide to the workshop, not your submission.

## 1. Create or edit README.md in your repository

1. Open **your project repository**, not the Madad course repository. Select the branch you intend to submit. If your trainer has not asked you to use a separate branch, use your repository’s default branch.
2. If the repository already has a README, open it and click the **pencil icon** to edit it. If it does not, from the repository’s top-level **Code** page choose **Add file → Create new file**, and name it **README.md**. If your repository is completely empty, GitHub may show **creating a new file** in its Quick setup section instead.
3. Put the README at the **top level**, beside the notebooks folder, not inside it. The top-level Code page should show it automatically.
4. Write the sections below. Use **Preview** to check that your headings, links, and tables render before committing. Select **Commit changes…**, give the commit a clear message such as **Document setup and verified results**, and commit to the intended branch. On a protected branch, follow your repository’s pull request process instead.
5. Return to the Code page and open your links. A Colab save updates your notebook copy; it does **not** commit changes to a GitHub README.

See [GitHub’s steps for creating a file](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files) and its [Markdown formatting guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).

## 2. Explain the project and its boundaries

- Name your project. In two or three sentences, explain the fulfilment team's problem, who uses the output, and what your pipeline delivers. Distinguish preparing shipment features from training or deploying a model.
- State that the input data are synthetic. Explain the difference between an order ID, event ID, and arrival ID. Distinguish when an event happened from when it became available to the pipeline.
- Sketch the data flow with a short text diagram or an image committed to your repository. Show where the batch and file stream enter, what Bronze preserves, what Silver accepts, what is quarantined, and what Gold publishes. State the grain: one event per event ID in Silver; one row per eligible order and daily snapshot in this workshop's Gold.
- Link to your own notebook from your README using the relative path **notebooks/Madad.ipynb**. If you add an evidence folder or diagram, link to it only after creating it. Do not link to an output saved only on your computer or to an instructor's Drive copy.

## 3. Give someone a clean run path

- Start with your committed **Madad.ipynb**. Explain how to open it in Colab. For a private repository, the reviewer can download it from GitHub and upload it to Colab after access is granted. If you include an Open in Colab link, point it at **your** repository and notebook path and test it with the intended access.
- Specify **Colab CPU** and the run order: two Setup cells first, then Day 1, Day 2 and Day 3 in order. Tell the reader to wait for **Setup OK**. Say that the first setup needs internet for dependencies; it needs no API key, Docker, GPU or paid service. Record the versions shown by your own run, not versions you assume.
- Explain the difference between a **fresh runtime** and a **repeat run in the same runtime**. A reset discards temporary tables and the checkpoint; rerun Setup and the earlier sections to rebuild. A rerun on the same checkpoint and same files should not ingest those files again.

## 4. Report your results with evidence

Write your own observed numbers after the final run. If a check did not run, say so. Use [the course reference checks](EXPECTED_RESULTS.md) to compare, not to fill in a result you did not observe.

- **Day 1:** report the Bronze count and the independent check of distinct CREATED orders.
- **Day 2:** report raw arrivals, accepted events, quarantined arrivals and exact replays. Explain the deliberate bad-contract test, why it was blocked, what happened to Gold, and what you reprocessed. This expected exercise failure is not a failed notebook run if the test caught it and the recovery check passed.
- **Day 3:** report Bronze, Silver, quarantine, replays, and Gold counts. State what a rerun with the unchanged checkpoint ingested, and whether Batch versus Streaming and bulk versus single-order features matched. Explain why a re-sent event is not counted twice, and why an event arriving at or after the **09:00 UTC** cutoff cannot appear in that snapshot.
- Link the evidence you actually committed or point to the named cell where the output appears. If you include **run_report.json**, copy or download it from the runtime before it resets and commit only the report, not the temporary data folders. When comparing timing, say it is a small teaching fixture, not a production performance result.

## 5. Check your submission

- The root README opens and explains the project in your words. It points to your notebook, not just the course repository.
- A reviewer could start from a fresh Colab session using your instructions. If you did not make a clean rerun, mark that as unverified.
- The reported numbers match your own notebook output; links and the intended submission branch or commit work.
- No credentials, personal data, real order records, runtime checkpoints or Delta data folders are committed. If your repo is private, grant reviewer access through your trainer's instructions.
- Follow the [course submission instructions](SUBMISSION.md) for saving the notebook and submitting your repository or final commit link.
