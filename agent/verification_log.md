# Verification Log — Ungrounded Baseline vs. Grounded Run

# Verification Log

Claims taken from the guided reply in `agent/run_1.md`, each checked against my own committed outputs.

| # | Claim in the guided reply | Checked against | Verdict |
|---|---|---|---|
| 1 | The ten shortlisted districts are 1225, 1130, 1150, 1146, 1123, 1148, 1210, 1125, 1142, 1167 | `outputs/part_c_top10.csv` (ten rows, same order) | supported |
| 2 | Jainagar (1225, West Bengal) has score 1.9207 | `outputs/part_c_results.txt`: `rank_1_score = 1.9207` | supported |
| 3 | Six districts are safe: 1225, 1130, 1150, 1146, 1123, 1148 | `outputs/part_c_results.txt`: `stable_in_all_four_count = 6`, ids 1123; 1130; 1146; 1148; 1150; 1225 | supported |
| 4 | Growth or literacy weights keep 9 of the ten; digital keeps 7 | `overlap_with_base_growth = 9`, `overlap_with_base_literacy = 9`, `overlap_with_base_digital = 7` | supported |
| 5 | Ramwada sits 0.0953 above rank 11 | `rank_10_score = 0.8868`, `rank_11_score = 0.7915`; 0.8868 - 0.7915 = 0.0953 | supported |
| 6 | Income was excluded because `corr_internet_income = 0.8077` and this does not show causation | `outputs/part_b_results.txt` | supported |
| 7 | The shortlist spans 5 states | `top10_states_distinct = 5` | supported |

## Defects found across the two replies
1. **Baseline (`baseline_run.md`):** it gave generic advice such as "rising middle-class spend" and "warehousing access". None of this is in my data or grounding pack, and it named no district. It was unusable for the decision.
2. **Guided reply, omission:** it calls four districts "weight-sensitive" but names a weighting for only one of them (Bhaur, 1210, under digital-heavy weights). It does not say which weighting removes the others. I computed it: under growth, 1142 drops out; under literacy, 1167 drops out; under digital, 1125, 1167 and 1210 drop out. A reader cannot plan the wave-2 districts without this.
3. **Guided reply, format:** the ten-row table came back as tab-separated text, not a Markdown table.

I found no wrong or invented number in the guided reply: I checked every district id, score and z-score in its table against `outputs/part_c_top10.csv`, and every count against the three results files.

## Baseline versus guided
The grounding pack turned an unanswerable question into a ranked list with exact ids, scores and overlap counts that all match my files. It did not make the weights less of a judgement, and the assistant still cannot say which weighting removes which district without being told. The final choice of weights and of which borderline districts to launch stays with me.
Note: after the guided run, the autonomy level in agent_spec.md was corrected from "Level 1" to "Level 2 — Co-pilot" to match the course ladder; the assistant's behaviour in run_1.md is unchanged by this.