# FIFA 22 Career Mode: Player Profiles and Squad Building

**Course:** CSC17104 — Programming for Data Science

**Institution:** Faculty of Information Technology, University of Science, VNU-HCM

**Project status:** In progress; dataset approval, team details, license, and final questions must be confirmed by the group.

## Project overview

This project explores player ratings and profile data in FIFA 22. The group is currently reviewing possible directions; the project scope and research questions have not been finalized. The dataset contains game-assigned ratings and profile information, not match outcomes, so findings will describe FIFA/SoFIFA data rather than real-world player performance or transfer value.

## Team

Responsibilities will be filled in after the group agrees on task ownership.

| Student ID | Name | Responsibilities |
|---|---|---|
| 24120040 | Dương Hoài Đức | `[To be agreed]` |
| 24120237 | Nguyễn Đình Tuấn | `[To be agreed]` |
| 24120230 | Dương Danh Toàn | `[To be agreed]` |

## Dataset

| Item | Details |
|---|---|
| Dataset | FIFA 22 Complete Player Dataset |
| Kaggle page | [stefanoleone992/fifa-22-complete-player-dataset](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset) |
| File used | `players_22.csv` |
| Publisher | Stefano Leone; the dataset is described as sourced from SoFIFA. Confirm the collection details against the Kaggle metadata before submission. |
| Preliminary dimensions | A preliminary check reports 19,239 rows and 110 columns. Recalculate and record the final dimensions in `01_collection_exploration.ipynb`. |
| License | `[Verify the exact license and attribution requirements on the Kaggle page before submission.]` |
| Instructor approval | `[Pending / Approved on YYYY-MM-DD]` |

The Kaggle download can include files for multiple editions and female-player data. The current analysis file is `players_22.csv`; treat the other files as out of scope unless the group agrees to include them and documents the expanded time coverage. Do not make cross-edition claims just because additional files are present locally. Record the download date, what one row represents, collection method, population, time coverage, and known limitations in the collection notebook.

### Data considerations

- Player ratings, `value_eur`, and `wage_eur` are FIFA/SoFIFA values, not match statistics or real transfer and contract records.
- A preliminary data review found many `wage_eur` values at the €500 floor. Recheck the rate before wage analysis and explain how the group handles it.
- Some outfield skill fields are structurally missing for goalkeepers. Analyze goalkeeper fields separately instead of dropping all rows with any missing value.
- Position-rating columns may contain strings such as `89+3`. Document and validate the parsing rule before using them.
- Keep the downloaded CSV unchanged in `data/raw/`. The repository ignores raw and processed data files; do not commit large data files.

## Research questions

The group has not finalized its research questions or ownership yet. This section will be completed after team discussion, initial data exploration, and instructor approval. The final project will meet the required question count and include at least one ML question.

## Related public analyses

The dataset is widely used. The group must add any other notebooks or analyses found during its own search and explain how the final questions and methods differ.

- [FIFA 22 Data Analysis — GitHub](https://github.com/vikrampande7/FIFA22-DataAnalysis): covers player rankings, age and performance, nationalities, positions, club summaries, and value prediction.
- [FIFA 22 analysis using SQL and Python — Kaggle](https://www.kaggle.com/code/mayuriawati/fifa-22-analysis-using-sql-and-python): another public analysis of the player dataset.

The group will document how its finalized questions and methods differ from related public work. Cite any reused idea, code, or figure; do not reuse another analysis without attribution.

## Key findings

Complete this section only after the group reruns the analysis and verifies the results. Do not copy preliminary feasibility-check numbers as final findings.

- **Finding 1:** `[Add a result with a specific number and its meaning.]`
- **Finding 2:** `[Add a result with a specific number and its meaning.]`
- **Finding 3:** `[Add a result with a specific number and its meaning.]`
- **Most surprising finding:** `[Explain why it was surprising.]`

## Repository structure

```text
fifa_22_players/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── .gitignore
├── docs/
├── data/
│   ├── raw/                 # players_22.csv (download locally; not committed)
│   └── processed/           # Derived data files (not committed if large)
├── src/                     # Reusable code
│   ├── __init__.py
│   └── utils.py
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb    # Split by question if it becomes too large
│   └── 03_ml_question.ipynb
└── slides.pdf               # Add before submission
```

## Reproducing the project

Run these commands from the `fifa_22_players/` directory.

1. Create the Conda environment if needed, then activate it:

   ```bash
   conda env create -f environment.yml
   conda activate min_ds-env
   ```

   If you already created `min_ds-env` for the course from the same environment file, skip the create command and activate the existing environment.

2. Download `players_22.csv` from the [Kaggle dataset page](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset) and place it at:

   ```text
   data/raw/players_22.csv
   ```

   The raw file is ignored by Git and should not be committed.

3. Start JupyterLab:

   ```bash
   jupyter lab
   ```

4. Run notebooks in order:

   1. `notebooks/01_collection_exploration.ipynb`
   2. `notebooks/02_analysis.ipynb` (or the per-question analysis notebooks, if split)
   3. `notebooks/03_ml_question.ipynb`

## Presentation and academic integrity

The group presentation is 15 minutes, followed by 10 minutes of Q&A. Every member presents their own questions and should be prepared to explain any part of the project.

LLM tools may be used as tutors for concepts, errors, or library functions. Record significant use in [`LLM_USAGE.md`](LLM_USAGE.md): tool, prompt or task, and how the response was checked or adapted. The group must understand and be able to explain every submitted analysis and code section.
