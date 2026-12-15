# Google Colab from zero: write, run, save, and commit

**Know what you are saving.** The Colab notebook in **Google Drive** is your editable working copy. The **runtime** is the temporary computer that executes the cells. The notebook in **your GitHub repository** is the version your trainer can review. Saving in one place does not automatically update the others.

## 1. Sign in to Colab with a Google account

1. Open [Google Colab](https://colab.research.google.com/) in a desktop browser if possible. If asked, choose **Sign in** and use an existing Google account that can access Drive. There is no separate Colab account.
2. Don't have a Google account? Follow [Google's account creation steps](https://support.google.com/accounts/answer/27441), then return to Colab and sign in. A Google account and a GitHub account are separate. For the workshop, use the free Colab CPU runtime; you do not need to buy Compute Units or subscribe.
3. Click the account icon and check you are using the intended Google account. Open [Google Drive](https://drive.google.com/) with that same account. If a managed school or work account blocks Colab or Drive, ask your trainer which account or approved alternative to use.

## 2. Start with a blank notebook for practice

1. On the Colab home page choose **New notebook**. From an open notebook you can also use **File → New notebook**.
2. Click the name at the top, often **Untitled0.ipynb**, and rename this practice file **Colab_Practice.ipynb**. This file is only for practice; it is not your Madad submission.
3. Select **+ Code** to add a code cell. Click **inside** the cell and type your Python or paste code copied from your instructions. Paste only the Python lines, not the Markdown fence marks, line numbers, Python prompts, or output you copied along with it. Keep the original indentation.
4. Try a one-line check: type `print("Hello, Colab!")` and click the **play triangle ▶** to the left of the cell. If needed, click **Connect** and wait for Colab to assign a runtime. **Shift+Enter** also runs the selected cell. You should see **Hello, Colab!** below it.
5. Select **+ Text** when you want to write a heading, note, or explanation instead of Python. Add separate code cells for separate steps. Run earlier cells before later cells that use their variables. When you edit a cell, re-run it and any cells that depend on it; old output does not prove the edited code ran.
6. Choose **File → Save** to save your Drive copy (or use **Ctrl+S** / **Cmd+S**). Check the save status, then reopen it from Colab **File → Open notebook → Google Drive** or search Drive for its filename. If you cannot find it, check the account icon first.

## 3. Start the actual Madad project the right way

1. [Open the public Madad notebook at Setup](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=setup). Choose **Copy to Drive**, or **File → Save a copy in Drive**. Open the copied file, then rename it **Madad.ipynb**. Do not rebuild Madad in the blank practice notebook. The starter already contains the setup, data, and lab sections in the correct order.
2. In **Runtime → Change runtime type**, choose a CPU runtime (if the menu shows **Hardware accelerator**, choose **None** or **CPU**, whichever is offered). Connect and run the **two Setup cells** from top to bottom. Wait for **Setup OK**. The first run downloads Spark and Delta, so it may be quiet for a few minutes. There is no API key, GPU or Docker requirement.
3. Run **Day 1** only on the first day. On Day 2 and Day 3, reopen **the same Drive copy** and continue the next section. Add any extra Python in its own code cell in the relevant day's section, and explain your results in a text cell. Do not create a new Madad notebook each day.
4. If your session restarts, Drive still has saved code and notes, but the runtime may have lost Python variables, temporary tables, checkpoint files and generated reports. Reopen your saved notebook, run Setup and replay earlier sections to rebuild what today's lab needs. Reading visible old output is not the same as rebuilding the runtime. You do not need to mount Google Drive to run Madad.
5. Save the Drive copy at the end of each session. Review [the reference results](EXPECTED_RESULTS.md) and keep evidence of your own run. To keep a file created by the runtime, download it before resetting or closing the runtime; saving the notebook in Drive does not save those separate files.

**If the public notebook doesn't open directly:** download [the raw notebook from GitHub](notebooks/Madad.ipynb) using **Download raw file**. In Colab choose **File → Upload notebook**, select that file, and confirm your editable Drive copy is saved. Do not copy source JSON into a code cell.

## 4. Option A: Connect Colab to GitHub and commit from Colab

First follow the [GitHub account and repository guide](SUBMISSION.md) if you have not created your own repo. Initialize it with a root README so it has a first commit and a branch.

1. Open **your editable Drive copy of Madad**. Save it in Drive first. Choose **File → Save a copy in GitHub**. On first use, Colab may open a GitHub sign-in or authorization window. Use your own GitHub account and review the permission it requests before approving. If your browser blocks the popup, allow it for Colab and retry once, or use Option B. If you do not want to grant private-repository access, use Option B.
2. In the Colab save dialog, choose **your owner/repository**, not the workshop repo. Choose your intended submission branch (usually **main**, unless your trainer gives you another). In the file path field enter **notebooks/Madad.ipynb**. Keep the same spelling, folder, and branch on all three days.
3. Write a short commit message about today's work, for example **Day 2: validate events and publish Gold**. Confirm the save. If Colab offers to replace an existing file, confirm only when you recognise the owner, repo, branch, and path as your own.
4. Open your repository on GitHub, select the branch you just used, open **notebooks → Madad.ipynb**, and check the latest commit and the new cell or note you added. If the GitHub version did not change, recheck those fields; a saved Drive copy is not proof that a GitHub commit happened.
5. Repeat after each day using your latest Drive copy. **There is no automatic commit when you press Save in Colab.** You don't need to connect again unless authorization expires or the account changes; you do need to make each commit explicitly.

## 5. Option B: Upload by hand without connecting Colab to GitHub

1. Save your working copy. In Colab choose **File → Download → Download .ipynb**. Download the notebook, not **.py** or a PDF. If the browser names it **Madad (1).ipynb**, rename the download to **Madad.ipynb** before uploading.
2. In a separate tab, sign in to GitHub and open **your repository**. Select the intended branch. Open its **notebooks** folder. If it does not exist on your first upload, use **Add file → Create new file**, enter **notebooks/.gitkeep**, add a short comment if needed, and commit. Then open the new folder.
3. While inside **notebooks**, choose **Add file → Upload files**. Select the downloaded **Madad.ipynb**. Before committing, verify it will land at **notebooks/Madad.ipynb** on your branch, not in the root or a second notebooks folder.
4. Enter a descriptive commit message and select **Commit changes**. If GitHub says your intended branch is protected, follow the trainer's branch or pull-request process. After the commit, open **notebooks/Madad.ipynb** and check **History** and the latest change.
5. Next time, repeat the download and upload for the same file path and branch. A browser upload creates a GitHub commit even though Colab is not connected. Do not upload the practice notebook or create a second Madad at a different path.

## Write the capstone narrative in your notebook

Your submitted notebook is the **Madad Capstone Project**, not a copy of the trainer's lesson handout. A reviewer should be able to follow **your explanation → your code → your result** without reading the workshop instructions separately.

### Replace lesson instructions, not working code

- Work only in **your own Drive copy**, not the course repository. Keep the course guide open separately if you still need its instructions.
- Before the final commit, replace the starter's teaching prompts, instructor directions, and answers-to-fill-in with your own explanation of the completed project. Do not copy course text into your final notebook or paste it into new text cells. You may build on the supplied starter code and synthetic data; credit the [Madad workshop starter](https://github.com/almiyead-rgb/madad-ae306-data-engineering-labs) and distinguish it from your changes and results.
- Keep the working code, setup, run order, tests, and evidence. Keep useful headings or navigation anchors if you edit the starter in place. Do not delete a code cell while trying to remove lesson text. On the final version, recheck the order and run the notebook from Setup through Day 3.

### Add and format text cells in Colab

1. Select a cell near where the explanation belongs, then click **+ Text**. For an existing text cell, double-click it to edit.
2. Use one top-level Markdown heading: **Madad | Capstone Project**. Use second-level headings for the project summary, objectives, project stages and final results. Give each stage its own clear heading rather than a long block of text.
3. In a text cell, `#` creates a title, `##` creates a section heading, `-` starts a bullet, and single backticks mark a short file name or command. Use a short paragraph or a few bullets per cell. Press **Shift+Enter** or click outside the editor to see the rendered text.
4. Place a text cell **before the code for each stage** so the reader knows what the next cells do. Place a short **result note after the important output** so the reader knows what it proves. Don't paste terminal output or long code into text cells; leave those in the code and output cells.

### What your narrative must cover

- **Project summary:** In your own words, explain who needs the data, the business problem, what you built, and the result of your run. This project prepares reliable shipment features; it does not train or deploy a model.
- **Project objectives:** State what your pipeline should accomplish and how you checked it. Tie each objective to an observable result, such as preserving raw events, preventing duplicate counting, or keeping data that arrived too late out of a snapshot.
- **Stage 1 — Batch and Bronze:** Explain the input, why you kept the original payload and provenance, your ETL/ELT comparison, and what the reconciliation showed.
- **Stage 2 — Quality, Silver and Gold:** Explain the rules you applied, what was accepted or quarantined, how you handled repeats, and how the cutoff controls Gold. Report what the intentional failed check proved and what happened after recovery.
- **Stage 3 — Streaming and verification:** Explain what generated new inputs, what the checkpoint tracked, the difference between a replay and a new arrival, and whether your Batch/Streaming and feature comparisons matched.
- **Final results and limitations:** Record your own observed counts and checks, explain your conclusions, and say what the small synthetic run does not show. If a check did not run, write that instead of copying the reference result. At minimum, explain why A16 is not a second Silver event and why E15 does not enter the 09:00 snapshot.

The **notebook text** explains decisions and results next to the work. The **GitHub README** is the short entry point for someone running and reviewing your project. Check both before you submit; they do not need identical wording.

## 6. Check before you leave or submit

- **In Drive:** the one working **Madad.ipynb** is saved in the right Google account.
- **In GitHub:** your latest commit shows your work in **notebooks/Madad.ipynb** on the submission branch. Your root **README.md** explains your actual run.
- **If something stops:** **NameError** after a restart usually means an earlier cell has not been run; replay in order. A notebook that opens but won't let you edit is usually the original; use **Copy to Drive**. If the wrong repo appears in Colab or authorization is blocked, use Option B.
- **For your trainer:** submit your own **public** GitHub repository or final commit link as described in [GitHub and submission instructions](SUBMISSION.md). A Drive link, screenshot or link to the public starter is not the project submission.

References: [Google Colab FAQ](https://research.google.com/colaboratory/faq.html) · [Google Colab's GitHub walkthrough](https://github.com/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb) · [GitHub's file upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
