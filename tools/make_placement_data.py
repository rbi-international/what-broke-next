"""Generate the synthetic campus placement dataset used throughout Part II.

The data is invented, not collected from any real college. It is generated so that it behaves like real
placement records, including the problems real records have. Run from the repository root:

    python tools/make_placement_data.py

Writes part02-classical-ml/data/placement.csv (1,200 students). The quirks are deliberate and documented in
part02-classical-ml/data/README.md, because later chapters teach how to find and fix each one.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "part02-classical-ml" / "data" / "placement.csv"


def make(n=1200, seed=2026):
    rng = np.random.default_rng(seed)
    branch = rng.choice(["CSE", "ECE", "EE", "ME", "CE"], size=n, p=[0.40, 0.20, 0.15, 0.15, 0.10])
    cgpa = np.clip(rng.normal(7.3, 1.0, n), 5.0, 9.9).round(2)
    backlogs = np.where(cgpa < 6.5, rng.poisson(1.6, n), rng.poisson(0.3, n)).clip(0, 6)
    projects = rng.poisson(1.0 + 1.2 * (branch == "CSE") + 0.5 * (cgpa > 8), n).clip(0, 8)
    internships = rng.poisson(0.4 + 0.25 * projects, n).clip(0, 3)
    communication = np.clip(rng.normal(6.2, 1.6, n), 1, 10).round(1)
    aptitude = np.clip(rng.normal(55 + 6 * (cgpa - 7.3), 14, n), 0, 100).round(0)
    certifications = rng.poisson(1.2, n).clip(0, 6)

    score = (-11.6 + 0.9 * cgpa - 0.55 * backlogs + 0.45 * projects + 0.6 * internships
             + 0.35 * communication + 0.035 * aptitude + 0.6 * (branch == "CSE") - 0.3 * (branch == "CE")
             + rng.normal(0, 0.9, n))
    placed = (rng.random(n) < 1 / (1 + np.exp(-score))).astype(int)
    package = np.where(placed == 1, np.clip(4.5 + 1.1 * (cgpa - 7) + 0.6 * internships + 1.2 * (branch == "CSE")
                                            + 0.03 * (aptitude - 55) + rng.normal(0, 1.1, n), 2.8, 30), np.nan)

    df = pd.DataFrame({
        "student_id": [f"S{i:04d}" for i in range(1, n + 1)],
        "branch": branch, "cgpa": cgpa, "backlogs": backlogs, "projects": projects, "internships": internships,
        "communication": communication, "aptitude": aptitude, "certifications": certifications,
        "placed": placed, "package_lpa": np.round(package, 2),
    })
    # Deliberate quirks of real records, taught in later chapters:
    miss_c = rng.choice(n, 36, replace=False)
    df.loc[miss_c, "communication"] = np.nan                       # 3% never sat the communication test
    miss_a = rng.choice(n, 24, replace=False)
    df.loc[miss_a, "aptitude"] = np.nan                            # 2% missing aptitude scores
    pct = rng.choice(n, 6, replace=False)
    df.loc[pct, "cgpa"] = (df.loc[pct, "cgpa"] * 9.5).round(1)     # 6 rows typed as percentage, not CGPA
    return df


if __name__ == "__main__":
    data = make()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(OUT, index=False)
    print("wrote", OUT.relative_to(ROOT), data.shape, "placed rate", round(data["placed"].mean(), 3))
    print(data.groupby("branch")["placed"].mean().round(3).to_dict())
