# AI Learning Assistant Adoption - Group 1
**DSA 1080A Programming for Data Science · Group Project 01**

How do university students use ChatGPT, how do they feel about it and what do they believe it does for them? This repository is a reproducible data investigation of **45,830 higher-education students** from two waves of the Global ChatGPT Student Survey (2023–24 and 2024–25), built with Python, pandas and Matplotlib. It answers five research questions about which study tasks students use ChatGPT for, perceived benefits, satisfaction with free and paid versions, emotions, and awareness of university ChatGPT policies. Findings are written for two audiences: **students** deciding how to use ChatGPT, and **university administrators** deciding how to set and communicate policy.

## Group members
| Name | Student ID |
|---|---|
| Aaron Muturi Mwangi | 202609421 |
| Frank Njenga Nganga | 202614751 |
| Hevel Mwasigwa Mweu | 202609308 |
| Lorine Achieng | 674687 |
| Patrick Waichigo | 202605183 |

## Key findings
1. **Students mainly use ChatGPT to digest and generate ideas, and this use is growing (RQ1).** Summarising (32.9% of users often/always), brainstorming (31.8%) and research assistance (28.4%) lead. Frequent use rose for all 12 tasks between 2023–24 and 2024–25, most for study assistance (+11.2 percentage points).
2. **Heavier users believe ChatGPT helps them more (RQ2).** Agreement that it improves grades rises from 2.91 (rare users) to 4.10 (extensive users) on a 1–5 scale.
3. **Paid subscribers are only somewhat more satisfied (RQ3).** Their mean satisfaction is 3.56 against 3.37 for free users, and the two distributions overlap heavily.
4. **More use goes with more positive emotions, not more negative ones (RQ4).** Positive emotions rise from 2.58 to 3.66 with use, while negative emotions stay near 2.
5. **Policy awareness is rising but low (RQ5).** Students aware of an institutional ChatGPT policy rose from 24.6% to 33.2%, but about half still don't know whether one exists.

The full write-up is in `report/final_report.pdf`, and a one-page summary is in `report/findings_summary.md`.

## Dataset provenance and usage rights
| | Wave 1 (2023–24) | Wave 2 (2024–25) |
|---|---|---|
| Source | [Mendeley Data](https://data.mendeley.com/datasets/ymg9nsn6kn/2) · DOI 10.17632/ymg9nsn6kn.2 | [Mendeley Data](https://data.mendeley.com/datasets/nv2343nwsb/2) · DOI 10.17632/nv2343nwsb.2 |
| Creators | Ravšelj, Aristovnik, Keržič, Tomaževič, Umek, Brezovar et al. (University of Ljubljana) | same team |
| Collection period | Oct 2023 – Feb 2024 | Oct 2024 – Feb 2025 |
| Raw size | 23,218 rows × 174 columns | 22,963 rows × 180 columns |
| Licence | **CC BY 4.0** (reuse with attribution) | **CC BY 4.0** |

The data is anonymous: the publishers removed free-text answers and e-mail addresses before release. The raw CSVs are redistributed in `data/raw/` under CC BY 4.0 with full attribution. Full source details, ethics and limitations are in `docs/Dataset Documentation.md`, and every column we use is explained in `docs/data_dictionary.md`.

**Scale check:** combined raw data is 46,181 rows. After cleaning, **45,830 rows × 184 columns** remain, so the brief's minimum of 15,000 × 10 is met.

## Installation
Requires Python 3.11+.

```bash
git clone <this repository's URL>
cd AI_learning_assistant_adoption
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate   · fish shell: source .venv/bin/activate.fish
pip install -r requirements.txt
jupyter notebook                   # opens Jupyter in the browser
```

To rebuild the report PDF you also need [pandoc](https://pandoc.org/) and a LaTeX installation with `xelatex`, then run `bash report/build_report.sh`.

## Execution order
The notebooks are numbered in the order they run, following the brief's four stages (01 foundations, 02 exploration, 03 cleaning and analysis, 04 visualisation). Open them from inside `notebooks/` and use **Kernel → Restart & Run All** on each, in order. Every notebook uses relative paths, and the whole repository rebuilds from the two raw CSVs alone. This was tested by deleting every generated file and re-running all 14 notebooks.

| Step | Notebook | Reads | Produces |
|---|---|---|---|
| 01 | `01_foundations.ipynb` | `data/raw/` | Python fundamentals and the shape proof (≥ 15,000 × 10) |
| 02a | `02a_data_loading.ipynb` | `data/raw/` | Loading both waves and first look at the data |
| 02b | `02b_exploration.ipynb` | `data/raw/` | `head`, `tail`, `info`, `describe` and profile |
| 02c | `02c_quality_audit.ipynb` | `data/raw/` | Quality audit (`docs/quality_audit_table.csv`) |
| 02d | `02d_reusable_functions.ipynb` | `data/raw/` | Reusable validation and missingness functions |
| 03a | `03a_combine_waves.ipynb` | `data/raw/` (both waves) | `data/processed/combined_waves.csv` (adds `year`, `uses_chatgpt`) |
| 03b | `03b_cleaning.ipynb` | `combined_waves.csv` | `data/processed/combined_waves_clean.csv` |
| 03c | `03c_before_after_cleaning.ipynb` | both combined files | Before/after cleaning summary |
| 03d | `03d_rq1_tasks.ipynb` | cleaned data | RQ1 tables, `report/rq1_tasks_by_year.csv` |
| 03e | `03e_rq2_benefits.ipynb` | cleaned data | RQ2 table, `visuals/usage_vs_efficiency_grades.png` (comparison bar chart) |
| 03f | `03f_rq3_satisfaction.ipynb` | cleaned data | RQ3 tables, `visuals/rq3_satisfaction_histogram.png` (distribution histogram) |
| 03g | `03g_rq4_emotions.ipynb` | cleaned data | RQ4 tables, `visuals/rq4_emotions_by_use.png` (grouped bar chart) |
| 03h | `03h_rq5_policy.ipynb` | cleaned data | RQ5 results, `visuals/rq5_policy_awareness.png` (category-share bar chart) |
| 04 | `04_rq1_line_chart.ipynb` | `report/rq1_tasks_by_year.csv` | `visuals/rq1_tasks_over_time.png` (time-series line chart) |

The processed files are committed, so any notebook from 03c onwards can also be run on its own. All charts share the style in `notebooks/chart_style.py`. Cleaning decisions and their reasons are in `docs/cleaning_log.md`.

## Folder structure
```
AI_learning_assistant_adoption/
├── README.md, requirements.txt, .gitignore
├── data/
│   ├── raw/           the two original survey CSVs (never modified)
│   └── processed/     combined_waves.csv (both waves) and combined_waves_clean.csv (analysis dataset)
├── docs/              dataset documentation, data dictionary, cleaning log, quality audit, proposal, questionnaires
├── notebooks/         numbered notebooks 01–04 + chart_style.py
├── visuals/           the five exported PNG charts
├── report/            final_report.pdf (+ source .md and build script), findings summary, dataset and ethics section
├── presentation/      final_slides.pdf
└── instructions/      the project brief
```

## Team contributions
| Member | Contributions |
|---|---|
| **Aaron** | Repository setup and restructure; project proposal (W1); data dictionary and data display (W2); RQ1 analysis; shared chart style; RQ1 time-series line chart; findings summary; report recommendations and limitations; final report assembly; notebook integration (numbered run order, reproducible cleaning, cleaning log, RQ2 correction), done together with the group on a call on 1 Dec; v1.0 tag and submission. Also completed RQ3 (analysis and distribution histogram), this README and the report's background, objectives and references. |
| **Frank** | Beginner Python notebook (`01_foundations`); data cleanliness check (W2); RQ4 analysis, grouped bar chart and report results paragraph |
| **Hevel** | Loading and shape proof (W1); loading the datasets with relative paths (W2); initial observations and data-quality issues (W2); data cleaning and processed dataset; RQ2 analysis and comparison bar chart; report methods and cleaning section; presentation slides |
| **Lorine** | One commit: corrected her student ID and typos in this README (10 Nov). No other contributions to the repository, report or slides. |
| **Patrick** | Dataset verification and documentation (W1); reusable functions (W2); combining the survey waves; before/after cleaning summary; RQ5 analysis and category-share chart; report dataset and ethics section |

### Weekly role plan (as agreed)
This is the plan the group agreed at the start. Where tasks were done by someone other than the person assigned, the **Team contributions** table above shows who actually did them.
<details>
<summary>Roles by week and timetable</summary>

**Timetable (final deadline: Wed 2 Dec)**

| Dates | Stage | Done when |
|---|---|---|
| Mon 23 – Tue 24 Nov | Foundations | Repo restructured, Week 2 work pushed, both waves combined |
| Wed 25 – Thu 26 Nov | Cleaning | Cleaned data saved in data/processed/ and still ≥ 15,000 rows × 10 columns |
| Fri 27 – Sat 28 Nov | Answers and charts | 5 RQs answered, 5 charts exported to visuals/ with captions, findings summary written |
| Sun 29 Nov – Wed 2 Dec | Report and submission | Restart & Run All works, report PDF and slides done, v1.0 tagged and submitted |

**W1:** Patrick ~ data verification and documentation (URL, creator, licence, collection period, limitations) · Aaron ~ repository setup · Frank ~ beginner Python notebook · Hevel ~ load the dataset and prove it meets the requirements · Lorine ~ write the proposal

**W2:** Lorine ~ loading the datasets reliably with relative paths · Aaron ~ showing parts of the data and creating a data dictionary · Frank ~ checking how clean the data is · Patrick ~ at least two reusable functions · Hevel ~ initial observations and potential data-quality issues

**W3:** Patrick ~ combining both survey waves (Tue 24 Nov), before/after cleaning summary (Thu 26 Nov), RQ5 (Fri 27 Nov) · Hevel ~ cleaning the data, saving it to data/processed/ and the cleaning log (Thu 26 Nov), RQ2 (Fri 27 Nov) · Aaron ~ restructuring the repo (Tue 24 Nov), RQ1 (Fri 27 Nov) · Frank ~ finishing 01_foundations (Tue 24 Nov), RQ4 (Fri 27 Nov) · Lorine ~ RQ3 (Fri 27 Nov)

**W4:** Aaron ~ shared chart style (Wed 25 Nov), time-series line chart for RQ1 and the 1-page findings summary (Sat 28 Nov) · Patrick ~ category-share horizontal bar chart for RQ5 (Sat 28 Nov) · Hevel ~ comparison bar chart for RQ2 (Sat 28 Nov) · Frank ~ grouped bar chart for RQ4 (Fri 27 Nov) · Lorine ~ distribution histogram for RQ3 (Fri 27 Nov)

**W5:** Patrick ~ report dataset and ethics section (Fri 27 Nov), notebook integration so Restart & Run All works (Tue 1 Dec) · Hevel ~ report methods and cleaning section (Sat 28 Nov), presentation slides (Tue 1 Dec) · Aaron ~ report recommendations and limitations and final report assembly (Tue 1 Dec), v1.0 tag and Blackboard submission (Wed 2 Dec) · Frank ~ report results paragraph for RQ4 (Sat 28 Nov) · Lorine ~ finalising the README and the report's background, objectives and references (Sat 28 Nov)

</details>

## Citation
Ravšelj, D., Aristovnik, A., et al. (2025). *Higher education students' early perceptions of ChatGPT: Global survey data* (V2) [Data set]. Mendeley Data. https://doi.org/10.17632/ymg9nsn6kn.2 · Aristovnik, A., et al. (2025). *Higher education students' evolving perceptions of ChatGPT: Global survey data from the academic year 2024–2025* (V2) [Data set]. Mendeley Data. https://doi.org/10.17632/nv2343nwsb.2
