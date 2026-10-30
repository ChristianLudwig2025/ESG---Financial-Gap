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
FY2023_DIR   = DATA_RAW / "fy2023"                                       # from Rohdaten/, pending
FY2025_DIR   = DATA_RAW / "fy2025"                                       # from Rohdaten/, pending

# ---- Known facts of the FY2024 data (from the SSRN version, Table 1) --------
# Used as assertions in 2_build: a different file breaks them.
FY2024_N_TARGETS      = 1033
FY2024_N_WITH_ACHIEV  = 698

# ---- Estimation settings ----------------------------------------------------
CLUSTER_VAR = "firm"          # firm-clustered SEs, as in the SSRN version
REF_INDUSTRY = "Industrials"  # reference category of the R pipeline
REF_INDEX = "DAX"
