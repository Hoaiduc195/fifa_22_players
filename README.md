# FIFA 22 Career Mode: Player Profiles and Squad Building

**Course:** CSC17104 — Programming for Data Science  
**Institution:** Faculty of Information Technology, University of Science, VNU-HCM  

---

## Overview

This repository contains our end-to-end data science project analyzing player ratings, financial indicators, and skill profiles in **FIFA 22** (EA Sports). 

The project covers six research questions in FIFA 22 Career Mode. We look at U21 player potential, club wage budgets, positional versatility, pressing, and how wages vary by international reputation and domestic or foreign player status.

---

## Team & Work Allocation

| Student ID | Full Name | Member | Assigned Questions |
|:---:|---|:---:|---|
| **24120040** | **Dương Hoài Đức** | Thành viên A | Predicting high-potential U21 wonderkids<br>Profiling players for high-intensity pressing tactics |
| **24120237** | **Nguyễn Đình Tuấn** | Thành viên B | Squad quality vs. wage bill efficiency<br>Positional versatility across tactical roles |
| **24120230** | **Dương Danh Toàn** | Thành viên C | Domestic vs. foreign player wages<br>International reputation and wages |

---

## Dataset

* **Source:** [FIFA 22 Complete Player Dataset on Kaggle](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset) by Stefano Leone, scraped directly from [SoFIFA](https://sofifa.com).
* **Scale:** 19,239 player records and 110 attributes.
* **License:** **CC0: Public Domain** (free for academic and educational exploration).
* **Primary Key:** `sofifa_id` (unique player ID).
* **Data Nature:** All attributes and finances (`value_eur`, `wage_eur`) are simulated in-game numbers designed for gameplay balance, not real-life match events or official contracts.

### Existing Work & Related Public Notebooks
Public exploratory notebooks exist for this dataset, including:
* [Kaggle — FIFA 22 Complete Player Dataset (Code / Notebooks)](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset/code) — mostly descriptive EDA, top-player rankings, club/nationality counts, and simple overall/value regression.
* [vikrampande7/FIFA22-DataAnalysis (GitHub)](https://github.com/vikrampande7/FIFA22-DataAnalysis) — descriptive visualizations of player ratings, positions, and club distributions.

**How our work differs:** Instead of descriptive rankings or raw group averages, every question is framed around a concrete Career Mode managerial decision and enforces rigorous data science practices:
1. **Confounder control:** Controlling for `overall`, `age`, `position`, and `league` (via fixed effects / stratified peer groups) rather than comparing raw averages that are heavily confounded by `overall`.
2. **Leakage-free ML:** Defining U21 "hidden gems" via `potential` residuals above `age + overall` expectation, removing target-leaking columns (`potential`, `value_eur`, `wage_eur`, `international_reputation`, club/ID), and evaluating with Average Precision (AP) on a held-out test set.
3. **Uncertainty & robustness checks:** Reporting 95% confidence intervals (HC3 robust standard errors / bootstrap), re-running models without €500 wage-floor leagues, and testing alternative formulas/thresholds.

---

## Research Questions

### Scouting U21 Hidden Gems
* **Focus:** Build a leakage-free classification pipeline to predict which U21 players possess exceptionally high future potential relative to their current age and baseline overall rating.
* **Lead:** Dương Hoài Đức (Thành viên A)

### Squad Quality vs. Wage Efficiency
* **Focus:** Aggregate composite team quality metrics against total wage expenditures to discover which clubs punch well above their financial weight in Career Mode.
* **Lead:** Nguyễn Đình Tuấn (Thành viên B)

### Positional Versatility and Rating Drop-offs
* **Focus:** Reshape multi-position ratings to measure how comfortably players can adapt to secondary tactical roles without suffering significant performance penalties.
* **Lead:** Nguyễn Đình Tuấn (Thành viên B)

### Optimal Profiles for High-Intensity Pressing
* **Focus:** Construct a composite pressing index (stamina, aggression, sprint speed, acceleration) to pinpoint players best equipped to sustain high-tempo pressure across different positions.
* **Lead:** Dương Hoài Đức (Thành viên A)

### The Cost of International Reputation
* **Focus:** Investigate whether higher international reputation tiers command an unjustified wage premium once we control for player age, position, league level, and actual in-game ability.
* **Lead:** Dương Danh Toàn (Thành viên C)

### Domestic vs. Foreign Player Wage Dynamics
* **Focus:** Combine external nationality-to-league data to assess whether foreign recruits face systemic wage differences compared to equivalent domestic players in the same league.
* **Lead:** Dương Danh Toàn (Thành viên C)

Implementation tasks and acceptance criteria are in [`docs/handoff/handoff_question_implementation.md`](docs/handoff/handoff_question_implementation.md).

---

## Key Findings

1. **U21 Hidden Gems (ML):** Using only current attributes (51 features, leakage-free pipeline), Random Forest achieves **AP = 0.223** (Logistic Regression **0.231**) on the held-out test set ($n = 700$), more than **2×** random guessing (AP = 0.103) and yielding **6/20** true hidden gems in the Top 20 shortlist (vs. ~2 by chance). It is useful for shortlisting candidates to scout, not for replacing manual review.
2. **High-Intensity Pressing Profiles:** Full-backs and wing-backs (`RWB`, `RB`, `LWB`, `LB`) lead in pressing score (~70) while center-backs (`CB`) rank lowest (~62). Under an alternative formula reducing speed weight from 1/2 to 1/3, **75.1%** (586/780) of peer-group Top-3 players remain in the Top 3; budget-friendly standouts include players like Alexander Bah (RB, OVR 75, pressing 87.75, €8.5M).
3. **Club Wage Efficiency:** A log-wage regression controlling for Top-11 average `overall`, squad size, and league achieves **$R^2 = 0.94$** (+18.7% wage bill per +1 Top-11 rating point). **34/55** most wage-efficient clubs hold across alternative specifications, led by **Lecce** (0.46× expected wage bill), Huddersfield, and Puebla, while **Celtic** spends the most relative to expectation (2.56×).
4. **Positional Versatility:** Outfield players average **3.58** viable roles (within ≤ 2 rating points of their best role), while **18.2%** can only play 1 role. **CM** (4.89) and **CAM** (4.56) are the most versatile bench options, whereas **CB** is the least versatile (1.86) — rankings stay stable across ≤ 1, ≤ 2, and ≤ 3 thresholds.
5. **International Reputation Wage Premium:** Raw wage gaps (+765% for tier 2; +2,064% for tier 3+ vs. tier 1) are heavily confounded by `overall`. After controlling for `age`, `C(overall)`, position, and league (HC3 SEs), the premium shrinks to **+8.1%** (tier 2) and **+20.2%** (tier 3+, 95% CI: +13.2% to +27.6%). Sensitivity checks without €500 wage-floor players remain positive (~+16%), though a worse-fitting quadratic `overall` specification flips the sign (−29.1%, $R^2$ 0.899 vs. 0.908).
6. **Domestic vs. Foreign Player Wages:** A raw **+113.4%** foreign wage premium disappears once we control for league, age, position, and `overall`, dropping to **+0.3%** (95% CI: −1.2% to +1.7%, crossing zero across all 4 robustness checks). However, league-level effects vary markedly: **9/26** leagues show clear differences (e.g., foreign players earn **−25%** in Liga MX vs. **+24%** in the Scottish Premiership).

---

## Project Structure

```text
fifa_22_players/
├── README.md                           # Project overview, team allocation, key findings, and reproduction guide
├── environment.yml                     # Conda virtual environment configuration (min_ds-env)
├── LLM_USAGE.md                        # Academic integrity log for LLM/AI assistance
├── .gitignore                          # Excludes raw data and temporary build files
├── docs/
│   ├── CSC17104_2026_Final_Project.pdf # Course syllabus and deliverable guidelines
│   ├── questions.md                    # Research question notes, including initial proposals
│   ├── handoff/                        # Internal team handoffs and checklists
│   ├── script/                         # Presentation scripts (script.md, script.pdf)
│   └── slides/                         # Slide source and build (slides.html, slides.pdf)
├── data/
│   ├── raw/                            # players_22.csv (downloaded locally, not committed)
│   └── processed/                      # Intermediate data and lookup tables
├── src/                                # Reusable Python utility modules
│   ├── __init__.py
│   └── utils.py                        # Logging, table validation, and summary helpers
├── notebooks/
│   ├── 01_data_collection.ipynb                # Data provenance, collection, and storage verification
│   ├── 02_data_exploration.ipynb               # Exploratory data analysis (EDA) and quality audit
│   ├── 03_u21_potential.ipynb                  # ML: Scouting high-potential U21 wonderkids
│   ├── 04_pressing_profile.ipynb               # Player profiles for high-intensity pressing
│   ├── 05_squad_wage_versatility.ipynb         # Squad wage efficiency and positional versatility
│   └── 06_wage_reputation_nationality.ipynb    # International reputation and domestic/foreign wages
└── slides.pdf                                  # Final presentation slides (root copy per deliverable guidelines)
```

---

## Reproducing the Pipeline

Follow these steps from the `fifa_22_players/` directory to reproduce the full project pipeline:

### 1. Set Up the Environment
Create and activate the course Conda environment:
```bash
conda env create -f environment.yml
conda activate min_ds-env
```
*(If you already have `min_ds-env` installed from previous course labs, simply run `conda activate min_ds-env`).*

### 2. Prepare the Raw Data
Download `players_22.csv` from [Kaggle](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset) and place it under the raw data folder:
```text
fifa_22_players/data/raw/players_22.csv
```
The raw file is roughly 13.6 MB and contains 19,239 rows. Do not modify or rename this file.

### 3. Run the Pipeline
Launch JupyterLab:
```bash
jupyter lab
```
Execute the notebooks in order:
1. **Data Collection & Provenance:** `notebooks/01_data_collection.ipynb` (verifies file integrity, source licenses, and download state).
2. **Data Exploration (EDA):** `notebooks/02_data_exploration.ipynb` (examines distributions, missing values, wage floors, and initial relationships).
3. **Scouting U21 Hidden Gems (ML):** `notebooks/03_u21_potential.ipynb` (leakage-free scikit-learn pipeline and cross-validated classification for U21 potential).
4. **High-Intensity Pressing Profiles:** `notebooks/04_pressing_profile.ipynb` (composite pressing index, peer-group comparison, and weighting sensitivity).
5. **Squad Wage Efficiency & Positional Versatility:** `notebooks/05_squad_wage_versatility.ipynb` (club wage efficiency modeling and multi-position drop-off analysis).
6. **International Reputation & Domestic/Foreign Wages:** `notebooks/06_wage_reputation_nationality.ipynb` (confounder-adjusted wage comparisons and robustness checks).

---

## Academic Integrity & LLM Usage

* The team used AI tools to discuss technical concepts, review and draft documentation, and help write and refine notebook code.
* Major AI prompts and their adaptations are systematically logged in [`LLM_USAGE.md`](LLM_USAGE.md) in accordance with the course's academic integrity policy.
