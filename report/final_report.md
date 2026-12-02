---
title: "How Higher-Education Students Use ChatGPT: Evidence from the Global ChatGPT Student Survey, 2023–24 and 2024–25"
subtitle: "DSA 1080A Programming for Data Science · Group Project 01: AI Learning Assistant Adoption · Group 1"
author:
  - "Aaron Muturi Mwangi (202609421) · Frank Njenga Nganga (202614751)"
  - "Hevel Mwasigwa Mweu (202609308)"
  - "Lorine Achieng (674687) · Patrick Waichigo (202605183)"
header-includes:
  - \usepackage{graphicx}
  - \usepackage{float}
  - \floatplacement{figure}{H}
date: "December 2026"
---

# 1. Background

ChatGPT became publicly available at the end of 2022, and within a year it was part of many university students' study routines. For students, this raises practical questions: which tasks is it actually useful for, and is it worth paying for? For universities, it raises questions of policy and academic integrity. Much of the public discussion relies on anecdotes. Our project instead uses a large, openly licensed international survey of higher-education students (Ravšelj et al., 2025; Aristovnik et al., 2025) to describe **how students use ChatGPT, how they feel about it and what they believe it does for them**, and how this changed between the academic years 2023–24 and 2024–25.

This is a descriptive data investigation built with beginner Python tools: pandas for data handling (McKinney, 2010) and Matplotlib for charts (Hunter, 2007). We do not build or evaluate an AI model.

# 2. Objectives and research questions

**Overall objective:** to investigate how higher-education students use ChatGPT, how their patterns of use relate to their perceived academic benefits, emotional experience and institutional context, and how these changed between 2023–24 and 2024–25, in order to inform students' and institutions' decisions about AI in study.

| # | Specific objective | Main users |
|--|----------------------------------------------------------|--------------|
| 1 | Compare students' perceived academic benefits across levels of ChatGPT use and subscription types | Students |
| 2 | Compare students' emotional experiences across levels of ChatGPT use | Students |
| 3 | Compare students' use of ChatGPT and awareness of ChatGPT policies across survey years and fields of study | Administrators |

| RQ | Research question | Objective |
|--|------------------------------------------------------------------|-----|
| 1 | Which study tasks do students use ChatGPT for most often, how does this differ by field of study, and how did it change between 2023–24 and 2024–25? | 3 |
| 2 | Do heavier ChatGPT users report greater study efficiency and grade improvement than lighter users? | 1 |
| 3 | Are paid subscribers more satisfied with ChatGPT than free users? | 1 |
| 4 | How do positive and negative emotions vary with how much students use ChatGPT? | 2 |
| 5 | Did the share of students aware of an institutional ChatGPT policy change between the two years, and do aware students worry more about cheating? | 3 |

# 3. Dataset and ethics

**Source.** The Global ChatGPT Student Survey, published on Mendeley Data by Dejan Ravšelj, Aleksander Aristovnik and colleagues (University of Ljubljana, Faculty of Public Administration) with an international network of co-contributors. We use two waves:

| | Wave 1 (2023–24) | Wave 2 (2024–25) |
|---|---|---|
| DOI | 10.17632/ymg9nsn6kn.2 | 10.17632/nv2343nwsb.2 |
| Collection period | Oct 2023 – Feb 2024 | Oct 2024 – Feb 2025 |
| Raw size (rows × columns) | 23,218 × 174 | 22,963 × 180 |
| Countries / territories | 109 | 120 |
| Licence | CC BY 4.0 | CC BY 4.0 |

Responses were collected through an online questionnaire (1KA) using convenience sampling via classroom promotion and university channels. Almost every answer is stored as a numeric code (for example 1 = Strongly disagree … 5 = Strongly agree), which we translated using the published questionnaires and documented in `docs/data_dictionary.md`.

**Scale requirement.** The combined raw data has 46,181 rows; after cleaning, 45,830 rows × 184 columns remain, well above the required 15,000 rows × 10 meaningful columns (verified with `df.shape` in the notebooks).

**Ethics and legal use.** Both waves are openly published under CC BY 4.0, which permits reuse with attribution; we credit the creators throughout. The data is anonymous: the publishers removed free-text answers and e-mail addresses before release, and participants were adults who gave voluntary consent under institutional ethics approval. Both files were downloaded on 16 November 2026 and are kept unchanged in `data/raw/`; all changes are made on copies in `data/processed/`. We analyse the data only at group level, did not try to identify any respondent and did not link it to any other source. Our repository contains no personal identifiers, credentials or private data. Because the sample is self-selected, we present results as descriptions of *these respondents*, not of all students worldwide, and we avoid causal language.

# 4. Methods

All analysis was done in Jupyter notebooks with pandas and Matplotlib, using relative paths so that the repository runs on any machine. The workflow was:

1. **Combine the waves.** The two files were concatenated with a `year` column (2023 / 2024). Because the ChatGPT-use question changed format (a single yes/no `Q13` in 2023–24; tick boxes `Q13a`–`Q13f` in 2024–25), a shared `uses_chatgpt` column was built from `Q13` and `Q13a`.
2. **Clean** the combined file (Section 5) and save it to `data/processed/combined_waves_clean.csv`.
3. **Answer each research question in its own notebook** (`03d_rq1_tasks` to `03h_rq5_policy`; the notebooks are numbered in the order they run, and the whole repository rebuilds from the raw files with Restart & Run All). Each one filters to the respondents who were asked the relevant questions, then uses `groupby()`, `value_counts()`, `crosstab()` and aggregations (mean, median, shares).
4. **Choose a summary measure that fits the data.** Most answers are ordinal 1–5 scales. Where we want to know *how many* students do something, we report the **percentage answering 4 or 5** (e.g. "often/always", "agree"). Where we compare groups on a scale, we report **means**, keeping the 1–5 labels on the charts so readers can interpret them. The two measures gave the same ranking wherever we compared them.
5. **Compare over time** by grouping by survey year. The waves are different samples, so these are comparisons between groups, not within individuals.
6. **Visualise** each answer with a different chart type, using a shared style (`notebooks/chart_style.py`) for consistent colours, fonts and export settings.

We did not run significance tests (beyond the scope of this course). With tens of thousands of respondents even tiny differences would be "significant", so we focus on whether a difference is large enough to matter in practice.

# 5. Data cleaning

Cleaning followed one principle: **never invent or silently delete answers; flag and explain instead.**

| Issue found | Treatment | Reason |
|----------------------|--------------------|----------------------|
| Exact duplicate rows (all 183 columns identical) | Removed (157 rows) | A repeated row adds no information |
| Near-empty rows (fewer than 7 of 183 cells filled) | Removed (194 rows) | At most 3 real answers; nothing to analyse |
| Text in the numeric age column `Q3` (e.g. "20Years") | Number extracted with a regular expression | Recovers valid answers |
| Birth years entered as ages (e.g. 2000) | Converted to age (survey year − birth year) | Clear intent of respondent |
| Ages outside the questionnaire's 18–100 range | Set to missing, row kept | The rest of the answers are valid |
| Stray spaces and empty strings in text columns | Stripped / set to missing | Prevents "Italy " ≠ "Italy" |
| Blank answers caused by survey skip logic | **Kept as missing** | Non-users were never asked Sections 2–9; filling would invent answers |
| Rating columns outside the 1–5 / 0–1 range | Checked: none found | Automatic `assert` checks stop the notebook if this changes |

**Before and after cleaning:**

| Measure | Before | After |
|---|---|---|
| Rows | 46,181 | 45,830 (351 removed) |
| Columns | 183 | 184 (added `Answered`, the number of filled cells) |
| Duplicate rows | 157 | 0 |
| Missing cells | 2,514,934 (29.8%) | 2,452,551 (29.1%) |

About 29% of cells remain empty, almost all because of skip logic and drop-out (later survey sections were only shown to ChatGPT users, and some respondents stopped part-way). Each analysis therefore states its own sample size. Every decision and its reason is recorded in `docs/cleaning_log.md`; the code is in `notebooks/03b_cleaning.ipynb` and `03c_before_after_cleaning.ipynb`.

# 6. Results

## RQ1: Which tasks do students use ChatGPT for?

Among 35,574 ChatGPT users who answered the task question (`Q18`), the most frequent uses were idea-handling tasks rather than producing finished work:

| Task (top 3 and bottom 2) | % often/always | Mean (1–5) |
|---|---|---|
| Summarising | 32.9 | 2.85 |
| Brainstorming | 31.8 | 2.87 |
| Research assistance | 28.4 | 2.75 |
| Professional writing | 15.2 | 2.11 |
| Creative writing | 12.9 | 2.02 |

Summarising and brainstorming are in the top three in **every field of study**. The clearest difference between fields is coding: 29.9% of Applied Sciences students use ChatGPT often for coding, against 11.8–17.1% in other fields. Between the two waves, frequent use rose for **all 12 tasks**, most of all study assistance (21.2% → 32.4%, +11.2 percentage points) and summarising (27.4% → 37.4%, +10.0 pp), which overtook brainstorming as the top task. Coding assistance barely changed (+0.2 pp) (Figure 1).

## RQ2: Do heavier users report greater benefits?

Yes, clearly. Agreement that "ChatGPT can increase my study efficiency" (`Q26e`) rises from 3.14 among students who use ChatGPT rarely to 4.30 among those who use it extensively, and agreement that it "can improve my grades" (`Q27b`) rises from 2.91 to 4.10 (30,046 users who answered all three questions). The increase is steady across all five levels of use and appears in both survey years (Figure 2). Light users are close to neutral about grade improvement; heavy users agree.

## RQ3: Are paid subscribers more satisfied?

Somewhat. We combined the three satisfaction statements (assistance, quality and accuracy of information; `Q24e`–`g`, correlations 0.55–0.74) into one score. Among 31,060 users:

| Version | Students | Mean score (1–5) | % satisfied (score ≥ 4) |
|---|---|---|---|
| Free | 27,138 | 3.37 | 32.8 |
| Subscription | 1,448 | 3.56 | 43.4 |
| Both | 2,474 | 3.51 | 39.0 |

Subscribers are more satisfied on each of the three statements and in both years, and the gap to free users grew from 0.14 to 0.20 points. However, the two distributions overlap heavily (Figure 3): paying goes with a small shift in satisfaction, not a different experience. In every group, *accuracy* was the aspect students were least satisfied with.

## RQ4: How do emotions vary with use?

Among 27,660 users who answered all 15 emotion items (`Q32`), the average positive-emotion score rose from 2.58 for rare users to 3.66 for extensive users, while negative emotions stayed close to 2 ("rarely") at every level (2.08 to 2.16), so the gap between positive and negative feelings widened from 0.50 to 1.51 (Figure 4). Happy, Excited, Proud, Relieved and Hopeful showed the largest increases. Within the negative group, Bored and Ashamed fell slightly with heavier use while Frustrated, Angry and Confused rose slightly. The pattern was the same in both years.

## RQ5: Policy awareness and worry about cheating

The share of users who said their institution has a ChatGPT policy or code of ethics (`Q20`) rose from **24.6% in 2023–24 to 33.2% in 2024–25**, while "I don't know" fell from 55.4% to 49.2% (Figure 5). Students who were aware of a policy agreed slightly more that "ChatGPT might encourage students to cheat" (`Q22b`: 3.17 vs 3.09), a negligible difference.

# 7. Visualisations

All five charts use the group's shared style and are exported to `visuals/`.

```{=latex}
\begin{figure}[H]\centering
\includegraphics[width=0.72\textwidth]{../visuals/rq1_tasks_over_time.png}
\caption{\textbf{Time-series line chart.} Share of ChatGPT users who use it often or always for each task, 2023--24 vs 2024--25. Four tasks are highlighted; the other eight (grey) also rose.}
\end{figure}

\begin{figure}[H]\centering
\begin{minipage}[t]{0.48\textwidth}\centering
\includegraphics[width=\linewidth]{../visuals/usage_vs_efficiency_grades.png}
\caption{\textbf{Comparison bar chart.} Mean agreement that ChatGPT increases study efficiency and improves grades, by level of ChatGPT use (1 = rarely, 5 = extensively).}
\end{minipage}\hfill
\begin{minipage}[t]{0.48\textwidth}\centering
\includegraphics[width=\linewidth]{../visuals/rq3_satisfaction_histogram.png}
\caption{\textbf{Distribution histogram.} Satisfaction scores of free and subscription users, as a share of each group. Dashed lines mark group averages.}
\end{minipage}
\end{figure}

\begin{figure}[H]\centering
\begin{minipage}[t]{0.48\textwidth}\centering
\includegraphics[width=\linewidth]{../visuals/rq4_emotions_by_use.png}
\caption{\textbf{Additional visual: grouped bar chart.} Average positive and negative emotion scores by level of ChatGPT use.}
\end{minipage}\hfill
\begin{minipage}[t]{0.48\textwidth}\centering
RQ5_FIGURE_PLACEHOLDER
\end{minipage}
\end{figure}
```

# 8. Recommendations

**For students**

1. **Use ChatGPT where peers find it most useful: digesting and organising material.** Summarising, brainstorming and study assistance are the most common, and fastest-growing, uses. They support learning without handing over the finished work.
2. **Verify before you rely.** Accuracy is the aspect users are least satisfied with, including paying users. Check facts, figures and references against course materials.
3. **Try the free version before paying.** Subscribers are only modestly more satisfied (3.56 vs 3.37), and the two groups' experiences overlap heavily; the free version meets most students' needs.
4. **Treat your own sense of benefit with caution.** Heavy users *believe* ChatGPT improves their grades and feel more positive, but this survey cannot show that it causes better results.

**For university administrators**

1. **Communicate existing policies, not only write new ones.** Even in 2024–25, about half of ChatGPT users did not know whether their institution had a policy. Put the policy in course outlines, orientation and learning platforms.
2. **Write guidance around the tasks students actually do.** Policies should say clearly whether summarising, brainstorming and study assistance are acceptable, since these are the main and fastest-growing uses.
3. **Offer field-specific guidance**, especially on coding assistance in applied-science programmes, where use is roughly twice as common as elsewhere.
4. **Teach verification skills** (information literacy) alongside AI use, given students' doubts about accuracy.

# 9. Limitations

- **Convenience sample.** Respondents were not randomly selected, and some countries and languages are over-represented, so results describe these respondents rather than all students.
- **Two different samples, not a panel.** Year-on-year changes compare different students and may partly reflect who responded (for example, a different country mix) rather than changing habits.
- **Self-reported perceptions.** Benefits, satisfaction and emotions are students' own views, not measured grades or behaviour.
- **Association, not causation.** Students who find ChatGPT helpful may simply use it more, or choose to pay for it.
- **Drop-out and skip logic.** Later survey sections were answered by fewer students (for example, 27,660 for emotions against 35,574 for tasks), and those who stopped early may differ from those who finished.
- **Ordinal scales.** Means of 1–5 codes assume equal steps between answers; we used percentages where possible and checked that both measures agree.
- **Changing products and wording.** ChatGPT's free and paid versions changed between the waves, and the use question was reworded, so the two years are not perfectly comparable.
- **ChatGPT only.** Other AI study tools are barely covered, so the findings do not describe AI learning assistants in general.

# 10. References

Aristovnik, A., Keržič, D., Tomaževič, N., Umek, L., Brezovar, N., … Ravšelj, D. (2025). *Higher education students' evolving perceptions of ChatGPT: Global survey data from the academic year 2024–2025* (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/nv2343nwsb.2

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

McKinney, W. (2010). Data structures for statistical computing in Python. In *Proceedings of the 9th Python in Science Conference* (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a

Ravšelj, D., Aristovnik, A., Keržič, D., Tomaževič, N., Umek, L., Brezovar, N., … (2025). *Higher education students' early perceptions of ChatGPT: Global survey data* (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/ymg9nsn6kn.2

Ravšelj, D., Keržič, D., Tomaževič, N., Umek, L., Brezovar, N., … Aristovnik, A. (2025). Higher education students' perceptions of ChatGPT: A global study of early reactions. *PLoS ONE, 20*(2), e0315011. https://doi.org/10.1371/journal.pone.0315011

# Acknowledgement of AI use

Aaron Muturi Mwangi used Claude (Anthropic's AI assistant, model Claude Opus 5.5) to help assemble and draft this final report, including the sections he wrote on behalf of other members, and to help produce the RQ3 analysis and its distribution histogram (`notebooks/03f_rq3_satisfaction.ipynb`). On a group call on 1 December 2026, the group also used Claude, through Aaron, to integrate the notebooks into one numbered, reproducible run order: fixing file paths, making the cleaning notebook reproduce the processed dataset, correcting the RQ2 study-efficiency variable (`Q26e`) in the notebook, report and slides, exporting every chart from code and writing `docs/cleaning_log.md`. Claude drafted code and text at his request, checked the figures against the dataset and helped with the report's layout. Other members' use of AI is declared in their own notebooks. All results were computed from the repository's data and notebooks, and each member takes responsibility for, and can explain, their own sections.
