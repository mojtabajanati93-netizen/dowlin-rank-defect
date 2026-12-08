"""
delta_analysis.py

Reproduces all tables reported in the paper from delta_results.csv.
"""

import pandas as pd

INPUT_FILE = "delta_results.csv"


def section(title):
    print()
    print("=" * 70)
    print(title)
    print("=" * 70)


def main():
    df = pd.read_csv(INPUT_FILE)
    print("Loaded", len(df), "knots from", INPUT_FILE)
    base = (df["Delta"] > 0).sum() / len(df)
    print("Base rate of Delta>0:", round(base*100, 4), "%")

    section("1. Knots with Delta > 0")
    pos = df[df["Delta"] > 0]
    print("Count:", len(pos))
    print(pos.to_string(index=False))

    section("2. The identity s = 2*tau")
    w = df[df["s"].notna() & df["tau"].notna()].copy()
    w["eq"] = w["s"] == 2 * w["tau"]
    print("Knots with s and tau known:", len(w))
    print("  satisfying s = 2*tau :", int(w["eq"].sum()))
    print("  violating s = 2*tau :", int((~w["eq"]).sum()))

    section("3. Small determinant and Delta > 0")
    for t in [5,10,15,20,50]:
        sub = df[df["determinant"].abs() <= t]
        n = len(sub)
        p = int((sub["Delta"] > 0).sum())
        r = 100.0 * p / max(n,1)
        print("  |det| <= %3d:  %5d knots, %d with Delta>0, rate = %.3f%%" % (t, n, p, r))

    section("4. The n_delta criterion")
    print(pd.crosstab(df["n_delta_Kh"], df["n_delta_HFK"], margins=True))
    v1 = df[(df["Delta"]>0) & (df["n_delta_Kh"]==df["n_delta_HFK"])]
    v2 = df[(df["n_delta_Kh"]!=df["n_delta_HFK"]) & (df["Delta"]==0)]
    print("Violations of 'necessary':", len(v1))
    print("Violations of 'sufficient':", len(v2))

    section("5. Thickness versus size")
    for nd in sorted(df["n_delta_Kh"].unique()):
        sub = df[df["n_delta_Kh"] == nd]
        print("  n_delta = %d:  %5d knots, median Kh rank = %.0f, max Kh rank = %d, Delta>0: %d" % (
            nd, len(sub), sub["rank_Kh"].median(), sub["rank_Kh"].max(), int((sub["Delta"]>0).sum())))

    section("6. Alternating versus non-alternating")
    for a in ["Y","N"]:
        sub = df[df["alternating"] == a]
        if len(sub)==0:
            continue
        d = dict(sub["n_delta_Kh"].value_counts().sort_index())
        print("  alternating = %s:  %5d knots, n_delta(Kh) dist: %s, Delta>0: %d" % (
            a, len(sub), d, int((sub["Delta"]>0).sum())))


if __name__ == "__main__":
    main()