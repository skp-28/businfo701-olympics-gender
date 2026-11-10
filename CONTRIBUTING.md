# How we work (GitHub Desktop)

## Every session
1. Open GitHub Desktop and click **Fetch origin**, then **Pull origin** before you start.
2. Work only in your own notebook in `notebooks/drafts/` (for example `drafts/prasad.ipynb`).
3. Before committing a notebook: **Kernel > Restart & Clear Output**. Outputs cause most merge conflicts.
4. Write a clear summary, for example `Clean SIGI 2023 XML and export to processed`.
5. Click **Commit to main**, then **Push origin**.

## Rules
- Never edit files in `data/raw/`. Save cleaned versions to `data/processed/`.
- Only the repo owner edits `notebooks/701_group_project.ipynb`. Send finished cells via your draft notebook.
- Shared functions go in `src/` so everyone uses the same cleaning logic.
- Files over 50 MB should not be committed. Add a download step in the notebook instead.
- If GitHub Desktop shows a conflict, stop and message the group before resolving it.
