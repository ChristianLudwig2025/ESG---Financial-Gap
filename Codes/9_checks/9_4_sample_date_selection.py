"""
9_4_sample_date_selection.py

Does the choice of the index-membership date for FY2024 select on performance?
Compares, for FY2024, firms by their membership at the start of 2024 and at the start of 2025
(both from the Eikon member list):
  stayers  = member at both dates
  entrants = member at the start of 2025 only (in the SSRN sample, which matches the
             composition at the start of 2025, but not members at the start of 2024)
  leavers  = member at the start of 2024 only (not in the SSRN sample; mostly not coded yet)
For coded firms: share of achieved targets and mean achievement, ESG vs financial.
Descriptive only (small groups); no test is a decision criterion.

Reads:  Codes/1_data/processed/targets_panel.parquet, index_members_eikon.csv
Writes: Codes/7_output/checks/9_4_sample_date_selection.txt
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "0_setup"))
import config as C  # noqa: E402

out = []


def say(msg=""):
    print(msg)
    out.append(str(msg))


panel = pd.read_parquet(C.DATA_PROCESSED / "targets_panel.parquet")
members = pd.read_csv(C.DATA_RAW / "index_members" / "index_members_eikon.csv", encoding="utf-8-sig")
say(f"Read targets_panel.parquet: {len(panel)} rows; member list: {len(members)} rows")

m24 = members[members["year"] == 2024].set_index("isin")["index"]
m25 = members[members["year"] == 2025].set_index("isin")["index"]
p = panel[(panel["year"] == 2024) & (panel["sheet"] == "FY2024")
          & panel["goal"].notna() & ~panel["to_be_coded"].astype(bool)].copy()
say(f"FY2024 target rows (sheet FY2024): {len(p)}")


def group(isin):
    a, b = isin in m24.index, isin in m25.index
    return {(True, True): "stayer", (False, True): "entrant",
            (True, False): "leaver", (False, False): "neither"}[(a, b)]


p["group"] = p["isin"].map(group)
say("\nFirms per group (coded FY2024):")
say(p.groupby("group")["isin"].nunique().to_string())

# all members at the start of 2024 that left by the start of 2025, coded or not
leavers_all = sorted(set(m24.index) - set(m25.index))
names = members.drop_duplicates("isin").set_index("isin")["name_common"]
coded = set(p["isin"])
say(f"\nLeavers (member start 2024, not start 2025): {len(leavers_all)}")
for i in leavers_all:
    say(f"  {names.get(i, i):45s} {m24[i]:5s} coded FY2024: {'yes' if i in coded else 'no'}")
ent = sorted(p.loc[p["group"] == "entrant", "isin"].unique())
say(f"\nEntrants in the coded FY2024 data: {len(ent)}")
for i in ent:
    say(f"  {names.get(i, i):45s} start 2025: {m25[i]}")
nei = p.loc[p["group"] == "neither", "firm"].unique()
say(f"Coded firms in neither list: {list(nei)}")

say("\nAchievement by group and target type (FY2024, coded firms):")
t = (p.groupby(["group", "is_ESG"])
       .agg(firms=("isin", "nunique"), targets=("goal", "size"),
            achieved_share=("achievement_ind", "mean"),
            mean_achievement=("achievement_share", "mean"),
            n_with_achievement=("achievement_share", "count"))
       .round(3))
say(t.to_string())

fin = p[p["is_ESG"] == "Finanziell"]
mk = fin[fin["goal_domain"] == "Market"]
say("\nMarket-based financial targets only:")
say(mk.groupby("group").agg(targets=("goal", "size"), achieved_share=("achievement_ind", "mean"),
                            mean_achievement=("achievement_share", "mean")).round(3).to_string())

OUT = C.OUTPUT / "checks" / "9_4_sample_date_selection.txt"
OUT.write_text("\n".join(out), encoding="utf-8")
print(f"\nWrote {OUT}")
