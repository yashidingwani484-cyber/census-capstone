# Census Capstone: India Tier-2 Opportunity Map

Decision Pack that scores Tier-2 districts for a consumer-brand launch and shortlists ten. All data is synthetic (from `generate_data.py`); no real district, census or company data is used.

## Run order (from the repository root)
```bash
pip install -r requirements.txt
python3 generate_data.py        # writes data/ (not committed)
python3 code/part_a.py          # cleaning, fingerprint, outputs/part_a_results.txt
python3 code/part_b.py          # state table, correlation, outputs/part_b_*
python3 code/part_c.py          # scores, shortlist, stability, outputs/part_c_*
```
Python 3.9+ with pandas, numpy, scipy (versions in `requirements.txt`).

## Fingerprint (also in `outputs/fingerprint.txt`)
```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Headline results
- 107 Tier-2 districts after cleaning; shortlist of ten led by 1225 Jainagar (score 1.9207).
- Income is not scored: `corr_internet_income = 0.8077` is above the 0.70 warning level.
- 6 districts stay in the top ten under all four weightings: 1123; 1130; 1146; 1148; 1150; 1225.

## Why each pinned cleaning rule is reasonable
1. **Duplicates dropped (12 rows):** an exact copy adds no information and would count a district twice; a blank is different, because the district itself is real.
2. **Defects counted after dedupe and before any fix:** the counts then describe the raw problem, not the repaired table.
3. **State standardised (19 spellings to 12):** the same state under several spellings would split groupby results.
4. **Literacy above 100 replaced by the median of valid values (75.4000):** a value over 100 is impossible; the median is robust to outliers. It was computed on valid values before anything was replaced.
5. **Blank internet and smartphone filled with the observed mean:** keeps the district in the analysis instead of losing a real row. The means (27.9530, 25.1102) were computed before filling and before the join.
6. **Inner join:** a district needs both tables to be scored; 10 economy-only rows have no demographics.
7. **Zero 2021 population dropped (2 rows):** growth cannot be computed from a missing population.
8. **`growth_pct` derived from the two census counts:** the one growth measure leadership asked for.
9. **Tier-2 pool only:** the launch decision is about Tier-2 districts.

## Files
- `code/`: one script per Part. `part_a.py` holds the shared cleaning function, imported by B and C.
- `outputs/`: every number used anywhere in the pack.
- `docs/`: KPI tree, data dictionary, findings, chart specification, executive memo.
- `agent/`: agent specification, grounding pack, baseline and guided runs, verification log.

## AI-help note
I used an AI assistant to help draft and debug the scripts in `code/` and to draft the wording of the written files. I ran all code myself, checked every number against `outputs/`, and can explain each step. The two assistant runs in `agent/` were done in a free chat assistant.
