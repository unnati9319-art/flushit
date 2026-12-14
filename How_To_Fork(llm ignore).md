## Simple guide: send your changes to the original repository

1. On GitHub, fork the repository. This makes a copy in your account.
2. Clone your fork to your computer. Replace `YOUR-NAME` and `REPO` with your GitHub username and repository name:

	```bash
	git clone https://github.com/YOUR-NAME/REPO.git
	cd REPO
	```

3. Create a branch for your changes:

	```bash
	git switch -c my-change
	```

4. Edit the files. Then save and commit your changes:

	```bash
	git add .
	git commit -m "Describe my change"
	```

5. Upload your branch to your fork:

	```bash
	git push -u origin my-change
	```

6. Open your fork on GitHub and click **Compare & pull request**. Make sure the pull request targets the original repository, write a short description, and click **Create pull request**.
7. The owner will review it. They may request changes; if so, edit your files, commit, and push again to the same branch. The owner can merge the pull request after approving it.
