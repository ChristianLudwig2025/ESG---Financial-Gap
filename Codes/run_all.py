"""
run_all.py: runs the whole pipeline, in order, each script in a fresh namespace.

    python Codes/run_all.py            # from the repo root

Each stage is self-contained (reads its inputs from files, writes its outputs to files),
so a single script can also be run on its own.
"""
import runpy
import sys
from pathlib import Path

CODES = Path(__file__).resolve().parent

# Stages in order. A script is added here in the same change that creates it,
# together with its row in claude/pipeline_map.md.
PIPELINE = [
    "2_build/2_1_load_targets.py",
    "2_build/2_2_build_master_file.py",
    "2_build/2_4_validate_master.py",
    "3_main/3_1_ssrn_replication_fy2024.py",
]

if not PIPELINE:
    print("No pipeline scripts registered yet (see claude/pipeline_map.md).")
    sys.exit(0)

for rel in PIPELINE:
    print(f"\n===== {rel} =====")
    try:
        runpy.run_path(str(CODES / rel), run_name="__main__")
    except SystemExit as e:          # a script may stop early on purpose (exit code 0)
        if e.code not in (0, None):
            raise
print("\nrun_all.py finished: all", len(PIPELINE), "scripts ran.")
