# Résumé workspace

- Edit `src/resume.tex` for résumé content while the draft is in progress. Keep the other font sources at their last synced revision, even when pushing draft edits.
- Preview the Inter draft with `task` for light mode and `task dark:inter` for dark mode.
- When the user confirms the draft is final, run `task sync`. It copies the draft into the IBM Plex Sans, Roboto, and Latin Modern sources, preserves each font setup, and checks all eight PDFs.
- Keep the shared dark palette in `src/dark/theme.tex`. The dark variants read from their corresponding light sources.
- Use `task check` to build and validate the current light and dark PDFs during drafting. Keep generated PDFs and build files out of Git.
