# GitHub guide: from your first account to your final Madad submission

You need **your own GitHub repository** and **one cumulative Madad notebook**. The public course repository is where you get the instructions and starter notebook; it is not where you submit your work. You can complete this guide in the browser without Git commands, GitHub CLI, a paid account, or a personal access token.

**New to Colab?** [Learn the notebook workflow first](COLAB_GUIDE.md), then use this page for your GitHub account, repository and final submission.

## 1. Create and verify your GitHub account

1. If you already have an account you can access, sign in and skip to Step 2. Otherwise, open [GitHub Sign up](https://github.com/signup) and follow the account creation prompts.
2. Choose a username that you can recognise later. Confirm that you can access the email address you enter. Complete GitHub's verification prompts and verify your email as directed. Use the free account; no payment details are required for this workshop.
3. Sign in. Click your profile icon and choose **Your profile**. Your username is the first part of your repository links. The display name on your profile may be different. Before creating or saving a repo, check that you are signed in to the intended account.
4. If GitHub asks you to set up two-factor authentication, follow the on-screen setup and keep your recovery codes somewhere private. Never put a password, recovery code, token, or verification code in your project.

See [GitHub's account creation guide](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github).

## 2. Create your own repository

1. While signed in, open [New repository](https://github.com/new), or use the **+** menu and choose **New repository**.
2. In **Owner**, choose your own account. Give the repository a simple name, for example **madad-yourusername**. Add a short description if you want.
3. Select **Public** for this workshop project if it will contain only material safe to share. If you prefer to work privately first, [switch to Public before submitting](#5-finish-and-check-the-reviewers-access). The repository must remain public until grading is complete.
4. Turn on **Add README** so GitHub creates the first commit and a default branch. Leave the other options unchanged unless your trainer says otherwise. Click **Create repository**.
5. On the repo’s **Code** page, check that the path shows **your username / your repo name**, that the README appears, and that the default branch is visible. It is typically named **main**. Use your actual branch name if it differs. Bookmark the **Code** page.
6. Open your top-level README and use the pencil icon to write about your project. Follow [Write your own project README](README_GUIDE.md) when you add the problem, architecture, run steps and evidence. Do not paste the course README as your own.

Once your repo is ready, [add the SDAIA course topic and explain your repository and data architecture](REPOSITORY_GUIDE.md). Keep one notebook and use the same submission branch.

See [GitHub's new repository guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).

## 3. Save your first notebook commit

1. [Open Madad in Colab](https://colab.research.google.com/github/almiyead-rgb/madad-ae306-data-engineering-labs/blob/main/notebooks/Madad.ipynb#scrollTo=setup), choose **Copy to Drive**, and open the copy. Name it **Madad.ipynb**. Complete today's lab in that copy; you will continue it tomorrow.
2. In your working Colab copy, choose **File → Save a copy in GitHub**. If Colab asks you to connect GitHub, confirm the account and, for a private repo, allow private repository access only if you are comfortable with that permission. If your organisation restricts it, you can use the browser upload method below instead. You do not need to generate a token.
3. In the save form, select **your repo**, the **same branch you intend to submit**, and enter the complete file path **notebooks/Madad.ipynb**. Use a descriptive commit message, such as **Day 1: land and verify the batch**. Confirm the save. Do not select the official course repository.
4. Open your repo in GitHub, switch to the branch you just used, and navigate to **notebooks → Madad.ipynb**. Confirm the new commit message appears in the file or branch history and that the notebook is the one you just edited. If an overwrite prompt appears when saving on Day 2 or Day 3, check the owner, branch and path before updating your own file.

**Browser upload alternative:** In Colab, use **File → Download → Download .ipynb**. Keep the downloaded name **Madad.ipynb**; remove a download-added suffix such as **(1)**. If the folder does not exist, use **Add file → Create new file** in your GitHub repo, enter **notebooks/.gitkeep**, and commit that small empty file (or one comment line). Open the **notebooks** folder, choose **Add file → Upload files**, upload the current copy, and commit it. Use this exact same folder and name for later versions. Check that you did not accidentally create a second notebook at the root or in another folder. [GitHub's upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)

## 4. Keep one notebook and record your progress daily

- **Day 1:** Commit the notebook with the Bronze results and your checkpoint note.
- **Day 2:** Open the **same Drive copy**, continue its Day 2 section, and commit the updated **notebooks/Madad.ipynb** on the same branch. Record your quality-gate result.
- **Day 3:** Continue the Day 3 section, check the replay and reconciliation, and commit the updated notebook to that same path. Finish the README with your own results and document any checks that did not run.
- In your notes, explain what you changed, what you checked, and what result you observed. Keep one file, not three notebooks or a ZIP for each day. GitHub keeps earlier versions in **History**.
- **A Colab save and a GitHub commit are different.** Saving the Drive copy does not push to GitHub. Use **Save a copy in GitHub** or the browser upload workflow each day. A Colab runtime reset also discards temporary tables and the checkpoint. In a fresh session, run Setup and replay earlier sections before running the current day.

## 5. Finish and check the reviewer’s access

Before the final commit, [write your own capstone narrative in Colab](COLAB_GUIDE.md#write-the-capstone-narrative-in-your-notebook): title, project summary, objectives, stage explanations and your final results. Replace training directions in your submission copy; keep the code and verification cells.

Read the [grading rubric and passing requirements](RUBRIC.md) before reviewing your final evidence. Run the [technical self-check](TECHNICAL_SELF_CHECK.md) after Day 3 and paste its latest report into a Text cell at the very end of your notebook before the final commit.

1. From a fresh **Colab CPU** runtime, run Setup and all three sections in order using your submitted version. Confirm the notebook opens and compare your results with [Expected results](EXPECTED_RESULTS.md). Keep your notebook and README current after any correction, and make another commit if needed.
2. At the end you should have a top-level **README.md** and **notebooks/Madad.ipynb**. Include the technical evidence your README cites: link the relevant notebook output, or add your saved **run_report.json** or short evidence in a separate **evidence** folder. Record the intentional contract rejection and recovery. Explain why A16 is not a new Silver event and why E15 does not enter the 09:00 snapshot. Do not upload data folders, Spark or Delta runtime files, checkpoints, secrets, or real records.
3. Make sure your own project repository is **Public**. If it is private, check the files, notebook outputs, and commit history for anything sensitive first. On GitHub use **Settings → General → Danger Zone → Change repository visibility → Change visibility**, select **Public**, and follow the confirmation prompts. Do not make a repo public if it contains personal data, real records, or credentials, including in earlier commits. If you previously committed a secret, revoke or rotate it and contact the trainer before publishing. [GitHub's visibility guide](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility).
4. Open your submitted link in a signed-out or private browser window. Confirm that the root **README.md** and **notebooks/Madad.ipynb** on the review branch both open without signing in. Check your relative links and **History** in GitHub. Leave your repository **Public** until the trainer completes grading; no collaborator invitation is needed.

## 6. Submit the GitHub link

Copy your **public** repository URL from its **Code** page and submit it through the channel your trainer specified. Include the branch name if it is not the default. If the trainer requests an exact version, open **Commits**, select your final commit, and copy that commit’s URL as well. Submit the link to **your project**, not the course repo, the Colab share link, the GitHub profile page, or a screenshot.

### Quick fixes

| Problem | What to check |
| --- | --- |
| GitHub shows 404 in a signed-out window | Check the owner, repository name and branch. Verify the repository is **Public** and try again. |
| Colab does not show your repo or branch | Ensure GitHub created the first commit and you connected the right account. If it still does not appear, use the browser upload method; GitHub visibility is checked separately at submission. |
| The notebook on GitHub looks old | Check the branch, file path and latest commit message. Saving to Drive alone cannot update GitHub. |
| You see several copies of Madad | Choose the current version and commit it to **notebooks/Madad.ipynb**. Submit only that path; don't delete files with work you still need. |
| You cannot change a protected branch | Follow the trainer's required branch or pull-request workflow instead of trying to bypass protection. |
