# Dataset and Ethics

## 1. Dataset

### Source and licence
For this project we used two public survey datasets from Mendeley Data about how university students see and use ChatGPT:

- **Early Perceptions of ChatGPT (2023-24):** https://data.mendeley.com/datasets/ymg9nsn6kn/2
- **Higher Education Students' Evolving Perceptions of ChatGPT (2024-25):** https://data.mendeley.com/datasets/nv2343nwsb/2

Both datasets use the CC BY 4.0 licence, which lets us reuse the data as long as we credit the authors. We downloaded both on 16 November 2026.

### Size and structure
The 2024-25 dataset has 22,963 rows and 180 columns. We combined it with the 2023-24 dataset into one table of 46,181 rows. We added a `year` column (2023 or 2024) to show which survey each row came from. Both surveys ask whether the student uses ChatGPT, but under different question codes (Q13 in 2023 and Q13a in 2024), so we joined them into one column called `uses_chatgpt`.

This meets the project requirement of more than 15,000 rows and more than 10 meaningful columns.

### Data cleaning
We cleaned the combined data in `notebooks/03b_cleaning.ipynb` and compared it before and after in `notebooks/03c_before_after_cleaning.ipynb`. The cleaned file is saved in `data/processed/`.

| | Before cleaning | After cleaning |
|---|---|---|
| Rows | 46,181 | 45,830 |
| Columns | 183 | 184 |
| Missing values | 2,514,934 | 2,452,551 |
| Duplicate rows | 157 | 0 |

We removed all 157 duplicate rows. We removed another 194 rows because they were almost empty: fewer than 7 of the 183 cells were filled in, which means at most 3 real answers (see `docs/cleaning_log.md`). We added one column, `Answered`, which counts how many cells each respondent filled in, so later analyses can see how complete each response is. Many missing values remain because many survey questions were optional or only shown to some students. We checked data types and categories, and we flagged unusual values (outliers) instead of deleting them.

### Limitations
- The answers are self-reported, so they show what students say they do, not what they really do.
- The two surveys had different students, so differences between 2023 and 2024 show change in the group surveyed, not change in the same people.
- We assumed Q13 and Q13a measure the same thing. Different question wording could affect this.
- There is a lot of missing data, which limits some of the analysis.

## 2. Ethics

### Using public data
We did not collect the data ourselves. The original authors published it openly for others to use, so we did not contact any students.

### Privacy
We use the data only for group-level analysis. We did not try to find out who any student is, and we did not link the data to any other source. In small groups we avoid reporting results that could point to one person.

### Credit and licence
We follow the CC BY 4.0 licence by crediting the original authors, linking to both datasets, and recording what we changed. The original files are kept unchanged. All our changes are made on copies saved in `data/processed/`.

### Fair use of results
The students who answered chose to take part, so the results may not represent all students. We describe patterns and do not claim that one thing causes another. We report missing and "other" answers openly instead of hiding them.

### Reproducibility
All our code is in this GitHub repository, and our notebooks are built to run from top to bottom with Restart & Run All, so anyone can repeat our results.
