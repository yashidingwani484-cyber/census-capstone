# Census Capstone — India Tier-2 District Launch Shortlist

## Project Overview
This repository reproduces an end-to-end market-entry analytics workflow to clean simulated Indian district demographic and digital-economy data, diagnose state-level patterns and indicator redundancies, score and stress-test a Top 10 Tier-2 district launch shortlist, and package grounded decision artifacts for leadership review.

## Repository Layout
* `generate_data.py` — Generates the deterministic synthetic raw CSVs (`data/demographics_raw.csv` and `data/digital_economy_raw.csv`, excluded from git via `.gitignore`).
* `helpers.py` — Shared data-loading, deduplication, distinct-count, formatting, and regression helper functions.
* `requirements.txt` — Pinned Python package versions (`pandas`, `numpy`, `scipy`).
* `code/part_a.py` — Part A data cleaning, state standardization, imputation, inner join, and Tier-2 pool summary script.
* `code/part_b.py` — Part B state-level comparison table and Pearson correlation analysis across Tier-2 indicators.
* `code/part_c.py` — Part C z-score standardization, weighted Top 10 Tier-2 ranking, and alternative-weight sensitivity analysis.
* `outputs/` — Committed plain-text and CSV results (`fingerprint.txt`, `part_a_results.txt`, `part_b_results.txt`, `part_b_state_table.csv`, `part_b_correlation.csv`, `part_c_results.txt`, `part_c_top10.csv`).
* `docs/` — Written deliverables (`kpi_tree.md`, `data_dictionary.md`, `part_b_findings.md`, `part_c_findings.md`, `chart_spec.md`, `executive_memo.md`).
* `agent/` — Grounded AI assistant specification (`agent_spec.md`), sourced grounding pack (`grounding_pack.md`), ungrounded vs. grounded transcripts (`baseline_run.md`, `run_1.md`), and verification audit (`verification_log.md`).

## How to Reproduce Every Output
Run all commands from the repository root (`census-capstone/`):

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
