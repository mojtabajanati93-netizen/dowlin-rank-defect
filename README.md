# Dowlin Rank Defect - Reproducibility Package

This repository contains the code and data used in the paper:

> **The Number of delta-Levels Detects Non-Vanishing Dowlin Rank Defects:**
> **Computational Evidence up to 13 Crossings**
> Akbar Dehghan Nezhad and Mojtaba Janati
> Iran University of Science and Technology, Tehran, Iran

## Contents

- `code/compute_delta.py` - reads raw KnotInfo CSV, produces `delta_results.csv`
- `code/delta_analysis.py` - reproduces all paper tables from `delta_results.csv`
- `data/delta_results.csv` - derived dataset (12,965 rows)
- `paper/main.tex` - LaTeX source of the paper

## Quick start

```bash
pip install pandas sympy

# Download raw input (required only if you want to regenerate delta_results.csv)
curl -O https://raw.githubusercontent.com/soehms/database_knotinfo/main/database_knotinfo/csv_data/knotinfo_data_complete.csv
mv knotinfo_data_complete.csv data/

# Generate dataset
cd code
python compute_delta.py

# Reproduce tables
python delta_analysis.py
```

## Requirements

- Python 3.9+
- pandas >= 1.3
- sympy >= 1.9

## Expected results

- Total knots: 12,965
- Knots with Delta > 0: 4 (13n_3663, 13n_4587, 13n_4639, 13n_5016)
- Knots with s = 2*tau: 12,965 (zero violations)
- n_delta cross-tabulation: (1,1):11283, (2,2):1678, (3,2):4

## Citation

```bibtex
@article{DehghanNezhadJanati2025,
  author = {Dehghan Nezhad, Akbar and Janati, Mojtaba},
  title  = {The Number of delta-Levels Detects Non-Vanishing Dowlin Rank Defects},
  year   = {2025},
}
```

## License

MIT. See `LICENSE`.
