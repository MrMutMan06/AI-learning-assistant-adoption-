# Cleaning log

**Input:** `data/processed/combined_waves.csv`: both survey waves combined by `notebooks/03a_combine_waves.ipynb` (46,181 rows × 183 columns, with the added `year` and `uses_chatgpt` columns).
**Output:** `data/processed/combined_waves_clean.csv` (45,830 rows × 184 columns).
**Code:** `notebooks/03b_cleaning.ipynb` (every step below), checked in `notebooks/03c_before_after_cleaning.ipynb`.
**Raw files:** `data/raw/` is never modified.

Guiding rule: **never invent or silently delete answers.** Every change is counted before and after, and anything we cannot justify from the questionnaire is flagged rather than changed.

## Decisions

| # | Issue | Evidence (from the notebook) | Treatment | Reason | Effect |
|---|---|---|---|---|---|
| 1 | Stray spaces and empty strings in text columns (`Q1`, `Q4`, `Q5`, `Q13f_text`, `source`, `uses_chatgpt`) | e.g. `"Fan S. Noli University  , economic faculty"` | Trimmed spaces, collapsed double spaces, turned `""` into missing. Spelling and capitals left unchanged | `"Italy "` and `"Italy"` would otherwise count as different values; changing spelling could alter meaning across 7 languages | 653 cells in `Q5`, 5 in `Q13f_text` |
| 2 | Exact duplicate rows | 157 rows identical to an earlier row in all 183 columns; most have only 3–4 filled cells (repeated blank submissions) | **Removed** | A repeated row adds no information and would double-count a response | −157 rows |
| 3 | Near-empty rows | Rows with fewer than 7 of 183 cells filled. Three cells (`source`, `year`, `uses_chatgpt`) are always filled, so these rows hold at most 3 real answers | **Removed** (`MIN_ANSWERS = 7`) | Too little information to use in any research question. Partial responses with 7+ filled cells are kept, because the survey is partial by design | −194 rows |
| 4 | New column `Answered` | — | Added: number of filled cells per row | Lets later analyses see how complete each response is | +1 column |
| 5 | Text inside the numeric age column `Q3` | 2 cells: `"20Years"` and `"19 سنة"` ("19 years" in Arabic) | Number extracted with a regular expression | Recovers the respondent's intended answer | 2 values recovered |
| 6 | Birth years typed as ages in `Q3` | 50 values between 1900 and 2015 (e.g. 2003) | Converted: age = survey year − birth year | The intent is clear | 50 values converted |
| 7 | Ages outside the questionnaire's range | Values below 18 (e.g. 2, 10, 17) or above 100 (e.g. 101, 189, 333) | **Flagged as missing**, row kept | The questionnaire allowed 18–100 and required adult respondents; the rest of the row is valid | 33 values set to missing |
| 8 | Rating columns out of range | All answer columns lie between 0 and 5; `0` appears only in the tick-box columns `Q13a`–`Q13f` | No change; automatic `assert` checks stop the notebook if this ever fails | No typos such as `55` or `-1` exist | — |
| 9 | Rare categories in `Q2` (codes 3 and 4) | 196 and 402 rows | **Kept** as real categories | Small but genuine answer options; noted as small samples | — |
| 10 | `uses_chatgpt = "other"` | 1,851 rows where the ChatGPT-use question was left blank | **Kept** as its own category; excluded from Yes/No comparisons | We cannot tell whether these respondents used ChatGPT | — |
| 11 | Blank answers from skip logic and drop-out | About 29% of cells are empty; non-users skip Sections 2–9, and missingness rises section by section | **Kept as missing**, never filled | Filling would invent answers for people who were never asked. Each analysis filters to the respondents who answered its questions and reports its own sample size | — |
| 12 | `Q13` (2023–24) vs `Q13a`–`Q13f` (2024–25) | `Q13` answered by 97% in 2023 and 0% in 2024; the reverse for `Q13a`–`f` | Kept separately; the shared `uses_chatgpt` column (built in `03a`) is used for comparisons | They are different question formats (yes/no vs tick boxes) | — |
| 13 | Data types | `Q3` stored as text because of decision 5 | Converted to numeric (`float64`); text columns stored as categories in memory | Allows numeric checks and grouping | — |

## Before and after

| Measure | Before | After |
|---|---|---|
| Rows | 46,181 | 45,830 (−351: 157 duplicates, 194 near-empty) |
| Columns | 183 | 184 (+`Answered`) |
| Duplicate rows | 157 | 0 |
| Missing cells | 2,514,934 (29.8%) | 2,452,551 (29.1%) |
| Rows by wave | 23,218 / 22,963 | 23,073 / 22,757 |

The cleaned dataset still far exceeds the 15,000 rows × 10 meaningful columns minimum; the notebook checks this with an `assert`.

## Reproducibility note (1 Dec 2026)

The changes below were made together on a group call on 1 December 2026, as part of integrating the notebooks.

The processed file was originally produced by an earlier version of the cleaning code. During notebook integration, `03b_cleaning.ipynb` was updated so that it reproduces that file exactly from the raw data (same 45,830 rows and 184 columns), with one correction: the earlier version converted every birth year using 2023, which made 2 respondents from the 2024–25 wave one year too young. They now use their own survey year. Age is not used in any research question, so no result changed.
