# Data

- `delta_results.csv` - derived dataset with 12,965 rows, one per prime knot up to 13 crossings.
  Columns: name, crossing_number, alternating, rank_Kh, rank_HFK, Delta, n_delta_Kh, n_delta_HFK, s, tau, determinant.
  This file is produced by `code/compute_delta.py` from the raw KnotInfo CSV.

- `knotinfo_data_complete.csv` - **NOT included** (file size ~89 MB).
  Download from:
  https://raw.githubusercontent.com/soehms/database_knotinfo/main/database_knotinfo/csv_data/knotinfo_data_complete.csv
  and place it in this directory before running `compute_delta.py`.
