"""
config.py
=========
Central paths and settings for the ESG-Financial Gap pipeline. All scripts import from here.
No absolute paths anywhere else.
"""
from pathlib import Path

# ---- Directory layout -------------------------------------------------------
CODES          = Path(__file__).resolve().parent.parent      # .../esg_gap_repo/Codes
REPO           = CODES.parent
DATA_RAW       = CODES / "1_data" / "raw"
DATA_PROCESSED = CODES / "1_data" / "processed"
OUTPUT         = CODES / "7_output"                           # logs, diagnostics (untracked)
LATEX_DIR      = REPO / "Latex-Dateien"                       # git-side copy of the paper
TABLES_DIR     = LATEX_DIR / "tables"
TABLES_APPX    = TABLES_DIR / "appendix"
# Local clone of the Overleaf project (sibling folder). Absent on a co-author's machine:
# the sync step then does nothing.
OVERLEAF_DIR   = REPO.parent / "overleaf_paper"

# ---- Raw data ---------------------------------------------------------------
FY2024_FILE  = DATA_RAW / "fy2024" / "Analysis_goal_achievement.xlsx"   # SSRN data, sheet "Ziele"
FY2024_SHEET = "Ziele"
# Copies of Rohdaten/ as received 30.10.2026 (originals: ESG-Financial Gap/Rohdaten/, md5 checked)
ROHDATEN       = DATA_RAW / "rohdaten_2026-10-30"
BENNET_FILE    = ROHDATEN / "Bennet_SDAX2025_DAXMDAXSDAX2023.xlsx"   # = "SDAX_2025 (1).xlsx"
FY2023_SHEET   = "Ziele 2023"          # DAX, MDAX, SDAX (Bennet)
FY2025_SDAX_SHEET = "Ziele 2025 SDAX"  # SDAX (Bennet)
SIMON_FILE     = ROHDATEN / "Simon_DAX2025_plus_FY2024.xlsx"         # = "Analysis_goal_achievement.xlsx"
FY2025_DAX_SHEET = "Ziele2025"         # DAX (Simon); its "Ziele2024" equals FY2024_FILE
# NOT used: the "Ziele2024" sheet in BENNET_FILE. It has 7 rows of other firms' FY2023
# targets pasted over Traton and Hornbach rows (checked 30.10.2026).

# Master Excel (built once by 2_2, then corrected by the coders; 2_1 reads it when present)
MASTER_DIR  = REPO.parent / "Rohdaten_final"
MASTER_GLOB = "ESG_Ziele_Panel_2023-2025_Stand_*.xlsx"
NO_TARGETS  = "keine Ziele offengelegt"     # value of `goal` for a firm-year without targets

# Review marks set by 2_10_mark_review.py: fill colour (ARGB) and meaning per kind. The colours
# avoid the yellow (FFFFFF00) already used in the master. 2_9 does not copy them to new rows.
REVIEW_FILLS = {
    "abweichung_hoch": ("FFF4B084", "Abweichung laut Prüfung, hohe Sicherheit: Vorschlag in der Notiz, bitte entscheiden"),
    "abweichung":      ("FFFCE4D6", "Abweichung laut Prüfung, mittlere oder niedrige Sicherheit: Vorschlag in der Notiz, bitte entscheiden"),
    "ueberzaehlig":    ("FFFF9999", "Ganze Zeile laut Prüfung überzählig: Begründung in der Notiz an goal, bitte entscheiden"),
    "tranche_neu":     ("FFFFC7CE", "Ganze Zeile aus dem Tranchenlauf eingefügt, ungeprüft: Tranche, Beleg und Sicherheit in der Notiz an goal, bitte entscheiden"),
    "neu":             ("FFC6EFCE", "Ganze Zeile von Claude eingefügt (mit Freigabe), Herkunft in comments und source"),
    "geaendert":       ("FFBDD7EE", "Zelle von Claude geändert (mit Freigabe), alter Wert in der Notiz"),
}
NOTE_AUTHOR = "Claude Prüfung"
NOTE_SIZE = (420, 240)       # width, height of the review notes; openpyxl resets them on load


def keep_review_notes(wb):
    """Give every cell note its readable size again before saving (openpyxl shrinks them)."""
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.comment is not None:
                    c.comment.width, c.comment.height = NOTE_SIZE

# ---- Known facts of the FY2024 data (from the SSRN version, Table 1) --------
# Used as assertions in 2_build: a different file breaks them.
FY2024_N_TARGETS      = 1033
FY2024_N_WITH_ACHIEV  = 698

# ---- Estimation settings ----------------------------------------------------
CLUSTER_VAR = "firm"          # firm-clustered SEs, as in the SSRN version
REF_INDUSTRY = "Industrials"  # reference category of the R pipeline
REF_INDEX = "DAX"
