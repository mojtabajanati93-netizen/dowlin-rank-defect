"""
compute_delta.py

Computes the Dowlin rank defect Delta(K) = rank(Kh~(K)) - rank(HFK^(K))
for all prime knots with at most 13 crossings.

Input : knotinfo_data_complete.csv
Output: delta_results.csv

Dependencies: pandas, sympy.
"""

import pandas as pd
import sympy as sp
import ast

INPUT_FILE = "knotinfo_data_complete.csv"
OUTPUT_FILE = "delta_results.csv"

a_sym, m_sym = sp.symbols("a m")


def kh_rank(s):
    if pd.isna(s):
        return None
    try:
        vec = ast.literal_eval(str(s))
        return sum(int(item[1]) for item in vec)
    except Exception:
        return None


def hfk_rank(s):
    if pd.isna(s):
        return None
    try:
        expr = sp.expand(sp.sympify(str(s).replace("^", "**"),
                                    locals={"a": a_sym, "m": m_sym}))
        return int(sum(c for c in expr.as_coefficients_dict().values()))
    except Exception:
        return None


def kh_delta_levels(s):
    if pd.isna(s):
        return None
    try:
        vec = ast.literal_eval(str(s))
        deltas = set()
        for item in vec:
            if len(item) >= 4 and int(item[1]) > 0:
                h, q = item[2], item[3]
                deltas.add(q - 2 * h)
        return len(deltas)
    except Exception:
        return None


def hfk_delta_levels(s):
    if pd.isna(s):
        return None
    try:
        expr = sp.expand(sp.sympify(str(s).replace("^", "**"),
                                    locals={"a": a_sym, "m": m_sym}))
        deltas = set()
        for term in sp.Add.make_args(expr):
            if term == 0:
                continue
            _, rest = term.as_coeff_Mul()
            pd_ = rest.as_powers_dict()
            A = int(pd_.get(a_sym, 0))
            M = int(pd_.get(m_sym, 0))
            deltas.add(2 * A - 2 * M)
        return len(deltas)
    except Exception:
        return None


def main():
    print("Loading", INPUT_FILE)
    df = pd.read_csv(INPUT_FILE, sep="|", low_memory=False)
    df["crossing_number"] = pd.to_numeric(df["crossing_number"], errors="coerce").astype("Int64")
    df = df[df["crossing_number"] <= 13].copy()
    print(len(df), "knots with crossing number <= 13")
    df = df[df["khovanov_reduced_rational_vector"].notna() &
            df["hfk_polynomial"].notna()].copy()
    print(len(df), "knots with both Kh and HFK data")
    df["rank_Kh"] = df["khovanov_reduced_rational_vector"].apply(kh_rank)
    df["rank_HFK"] = df["hfk_polynomial"].apply(hfk_rank)
    df["n_delta_Kh"] = df["khovanov_reduced_rational_vector"].apply(kh_delta_levels)
    df["n_delta_HFK"] = df["hfk_polynomial"].apply(hfk_delta_levels)
    before = len(df)
    df = df.dropna(subset=["rank_Kh","rank_HFK","n_delta_Kh","n_delta_HFK"]).copy()
    if before != len(df):
        print("WARNING: dropped", before - len(df), "rows with parse failures")
    df["Delta"] = df["rank_Kh"].astype(int) - df["rank_HFK"].astype(int)
    df["n_delta_Kh"] = df["n_delta_Kh"].astype(int)
    df["n_delta_HFK"] = df["n_delta_HFK"].astype(int)
    df["s"] = pd.to_numeric(df["rasmussen_invariant"], errors="coerce")
    df["tau"] = pd.to_numeric(df["ozsvath_szabo_tau_invariant"], errors="coerce")
    df["determinant"] = pd.to_numeric(df["determinant"], errors="coerce")
    df["alternating"] = df["alternating"].astype(str).str.strip()
    cols = ["name","crossing_number","alternating","rank_Kh","rank_HFK",
            "Delta","n_delta_Kh","n_delta_HFK","s","tau","determinant"]
    df[cols].to_csv(OUTPUT_FILE, index=False)
    print("wrote", OUTPUT_FILE, len(df), "rows")
    print("Total:", len(df), "| Delta>0:", (df["Delta"]>0).sum(),
          "| Delta=0:", (df["Delta"]==0).sum(),
          "| Delta<0:", (df["Delta"]<0).sum())


if __name__ == "__main__":
    main()