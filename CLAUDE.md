# ESG-Financial Gap

**project-type:** academic-research
**project-context:** work

## What this project is

"How Challenging Are ESG Targets in Executive Compensation? The ESG-Financial Performance
Gap" (Bannier, Ludwig, Mussmann; SSRN 6469820). Hand-collected, target-level data from
remuneration reports of DAX/MDAX/SDAX firms. FY2024 cross-section is published on SSRN;
we now extend it to a 2023-2025 panel to show that 2024 was no outlier, and strengthen
the design (within-firm comparison, ratcheting, ESG-score validation). Target: a good
C-journal. Christian leads; Heiko Mussmann continues the work during Christian's leave.

## Where things live

| Arm | Location |
|---|---|
| Analysis code | `Codes/` (`0_setup`, `2_build`, `3_main`, `4_robustness`, `7_output`, `9_checks`); run everything with `python Codes/run_all.py` |
| Settings and paths | `Codes/0_setup/config.py`. No absolute paths in scripts |
| Data (copy the scripts read) | `Codes/1_data/raw/` (untracked). Originals: the project folder `ESG-Financial Gap/` (FY2024: `Replication_package/data/Analysis_goal_achievement.xlsx`; FY2023 and FY2025: `Rohdaten/`). Copy in again when an original changes; never edit the copy |
| Master data file | `ESG-Financial Gap/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx`. The ONLY file the coders edit. `2_1` reads it when it exists (goal = "keine Ziele offengelegt" marks a firm-year without targets, an empty goal a placeholder still to be coded) |
| Shared copy (co-authors, coders) | Hessenbox folder "ESG - Financial Gap" (next.hessenbox.de). No sync client on this PC yet: up- and download by hand |
| Coding rules | `claude/codebook/Codebook_EN.docx` (v1.0) and the draft `claude/codebook/Codebook_EN_v1.1.docx` (tracked changes, 15.12.2026, decisions of 21., 23. and 28.12.2026 added on 29.12.2026). Until the draft is accepted, the wording in `claude/PROJECT_PLAN.md` 0.2 governs. Both are copies of the originals in `ESG-Financial Gap/`: when an original changes, replace the copy |
| Generated tables | `Latex-Dateien/tables/` (written by `Codes/7_output/`), then synced to the Overleaf clone |
| Manuscript | Overleaf project `6ae48b0c7788557907bcc2fd` is the LIVE channel, cloned as the sibling folder `../overleaf_paper/`. `Latex-Dateien/` is the git-side copy |
| Old R pipeline (reference for the FY2024 numbers) | `ESG-Financial Gap/Replication_package/code/` |

⛔ **`Codes/1_data/` is DATA, not code**, and holds licensed Refinitiv variables. The
`.gitignore` is deny-all + whitelist on purpose. Do not "simplify" it to an extension list.

⛔ **The GitHub repo was created by Overleaf's GitHub sync** for an earlier Overleaf
project (6ae4752f..., superseded 30.10.2026). A sync link cannot be removed, so the paper
moved to an unlinked copy (the ID above). Never link the live Overleaf project to GitHub.

## What to read, and when

- Where we stand: `claude/next_steps.md`.
- What is open: `claude/OPEN_ISSUES.md`.
- Which script does what: `claude/pipeline_map.md`. Read it before adding or moving a script.
- Which table goes where in the paper: `claude/output_spec.md`. Read it before writing output code.
- Handover and to-do list for Heiko: `claude/HANDOVER_Heiko.md`.
- Project plan (phases, owners, done criteria): `claude/PROJECT_PLAN.md`.
- The coders correct only the master Excel `ESG-Financial Gap/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx`; `2_2` never overwrites it.

## Conventions

- Python, environment from `requirements.txt` (`uv venv && uv pip install -r requirements.txt`).
- Standard errors clustered at the **firm** level (as in the SSRN version).
- Variable names follow `Codebook_EN.docx`. The FY2024 file still uses the old names
  (`company`, `achievement_binary`); `2_build` renames them, nowhere else.
- Every preliminary result is flagged as long as **MDAX FY2025** is missing; each panel
  analysis is also run on the DAX+SDAX sample present in all years.
- Tables are generated, never typed. The paper's `tables/` hold STATIC SSRN transcriptions
  until the replication reproduces them; then the generated file replaces it under the same name.
- Paper prose: no em-dashes and no semicolons.
