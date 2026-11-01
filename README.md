# FIFA 22 Career Mode: Player Profiles and Squad Building

**Course:** CSC17104 — Programming for Data Science

**Institution:** Faculty of Information Technology, University of Science, VNU-HCM

**Project status:** In progress; dataset approval, team details, license, and final questions must be confirmed by the group.

## Project overview

This project explores player ratings and profile data in FIFA 22 from the perspective of Career Mode players: scouting young prospects, choosing players for a play style, and building a squad within a wage budget. The dataset contains game-assigned ratings and profile information; it does not contain match outcomes. Findings describe FIFA/SoFIFA data and must not be presented as proof of real-world player performance or transfer value.

## Team and question ownership

The table below is a proposed split for a three-person group. Replace the placeholders and confirm the questions with the team and instructor.

| Member | Student ID | Name | Questions | Main responsibility |
|---|---|---|---|---|
| A | `[Student ID]` | `[Full name]` | Q1 (ML), Q4 | U21 prospect model; pressing profile analysis |
| B | `[Student ID]` | `[Full name]` | Q2, Q3 | Club wage efficiency; positional versatility |
| C | `[Student ID]` | `[Full name]` | Q5, Q6 | Goalkeeper profiles; reputation and wage analysis |

Each member owns two questions and presents them. Every member should be able to explain the full project during Q&A.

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

The current project copy is reported to contain only `players_22.csv`. Do not make cross-edition claims unless additional year files are obtained and documented. Record the download date, what one row represents, collection method, population, time coverage, and known limitations in the collection notebook.

### Data considerations

- Player ratings, `value_eur`, and `wage_eur` are FIFA/SoFIFA values, not match statistics or real transfer and contract records.
- A preliminary data review found many `wage_eur` values at the €500 floor. Recheck the rate before wage analysis and explain how the group handles it.
- Some outfield skill fields are structurally missing for goalkeepers. Analyze goalkeeper fields separately instead of dropping all rows with any missing value.
- Position-rating columns may contain strings such as `89+3`. Document and validate the parsing rule before using them.
- Keep the downloaded CSV unchanged in `data/raw/`. The repository ignores raw and processed data files; do not commit large data files.

## Research questions

The following six questions are the current proposal. Confirm or revise them as a group after the initial data exploration and instructor approval. The full question bank and alternatives are in [`questions.md`](questions.md).

| ID | Proposed question | Intended user | Depth criteria |
|---|---|---|---|
| Q1 (ML) | Among U21 players with similar age and `overall`, can a model identify players whose `potential` is unusually high relative to expectation? | Career Mode scout looking for hidden prospects | ML requirements in the project brief |
| Q2 | Which clubs have stronger squads relative to their total `wage_eur`, after accounting for squad size and league? | Player starting a low-budget Career Mode save | D3, D4, D6 |
| Q3 | Which players can cover several positions with little drop in position rating? | Player changing formation or choosing substitutes | D2, D3, D4, D5, D6 |
| Q4 | Which player profiles best match a high-pressing style, within comparable positions and `overall` ratings? | Player selecting a tactical style | D3, D4, D6 |
| Q5 | Which goalkeepers have stronger shot-stopping versus kicking profiles, among players of similar age and `overall`? | Player choosing a goalkeeper for a preferred build-up style | D3, D4, D5, D6 |
| Q6 | Among comparable players, is higher `international_reputation` associated with a higher `wage_eur`? | Career Mode player weighing reputation against wage budget | D4, D5, D6 |

The ML question will compare a trivial baseline and at least two models. Preprocessing and tuning will be performed within the training workflow; the held-out test set will be evaluated once. The group will justify its metric, analyze errors, and interpret the model as required by the project brief.

## Related public analyses

The dataset is widely used. The group must add any other notebooks or analyses found during its own search and explain how the final questions and methods differ.

- [FIFA 22 Data Analysis — GitHub](https://github.com/vikrampande7/FIFA22-DataAnalysis): covers player rankings, age and performance, nationalities, positions, club summaries, and value prediction.
- [FIFA 22 analysis using SQL and Python — Kaggle](https://www.kaggle.com/code/mayuriawati/fifa-22-analysis-using-sql-and-python): another public analysis of the player dataset.

This project focuses on Career Mode decisions and checks such as position flexibility, budget efficiency, tactical profile, and robustness. Cite any reused idea, code, or figure; do not reuse another analysis without attribution.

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
├── questions.md
├── environment.yml
├── LLM_USAGE.md
├── .gitignore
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

1. Create and activate the Conda environment:

   ```bash
   conda env create -f environment.yml
   conda activate fifa_22_players
   ```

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
