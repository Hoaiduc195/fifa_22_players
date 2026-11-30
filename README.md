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

## Project Structure

```text
fifa_22_players/
├── README.md                           # Project overview, team allocation, and reproduction guide
├── environment.yml                     # Conda virtual environment configuration (min_ds-env)
├── LLM_USAGE.md                        # Academic integrity log for LLM/AI assistance
├── .gitignore                          # Excludes raw data and temporary build files
├── docs/
│   ├── CSC17104_2026_Final_Project.pdf # Course syllabus and deliverable guidelines
│   ├── questions.md                    # Research question notes, including initial proposals
│   └── handoff/                        # Internal team handoffs and checklists
├── data/
│   ├── raw/                            # players_22.csv (downloaded locally, not committed)
│   └── processed/                      # Intermediate data and lookup tables
├── src/                                # Reusable Python utility modules
│   ├── __init__.py
│   └── utils.py                        # Logging, table validation, and summary helpers
├── notebooks/
│   ├── 001_data_collection.ipynb            # Data provenance, collection, and storage verification
│   ├── 002_data_exploration.ipynb           # Exploratory data analysis (EDA) and quality audit
│   ├── 003_q1_u21.ipynb                     # Q1 (ML): Scouting high-potential U21 wonderkids
│   ├── 004_q4_pressing.ipynb                # Q4: Player profiles for high-intensity pressing
│   ├── 005_q2_q3_squad_versatility.ipynb    # Q2 & Q3: Squad wage efficiency and positional versatility
│   └── 006_q6_q7_wage_analysis.ipynb        # Q6 & Q7: International reputation and domestic/foreign wages
└── slides.pdf                               # Presentation slides (added for final submission)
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
1. **Data Collection & Provenance:** `notebooks/001_data_collection.ipynb` (verifies file integrity, source licenses, and download state).
2. **Data Exploration (EDA):** `notebooks/002_data_exploration.ipynb` (examines distributions, missing values, wage floors, and initial relationships).
3. **Q1 — Scouting U21 Hidden Gems (ML):** `notebooks/003_q1_u21.ipynb` (leakage-free scikit-learn pipeline and cross-validated classification for U21 potential).
4. **Q4 — High-Intensity Pressing Profiles:** `notebooks/004_q4_pressing.ipynb` (composite pressing index, peer-group comparison, and weighting sensitivity).
5. **Q2 & Q3 — Squad Wage Efficiency & Positional Versatility:** `notebooks/005_q2_q3_squad_versatility.ipynb` (club wage efficiency modeling and multi-position drop-off analysis).
6. **Q6 & Q7 — International Reputation & Domestic/Foreign Wages:** `notebooks/006_q6_q7_wage_analysis.ipynb` (confounder-adjusted wage comparisons and robustness checks).

---

## Academic Integrity & LLM Usage

* The team used AI tools to discuss technical concepts, review and draft documentation, and help write and refine notebook code.
* Major AI prompts and their adaptations are systematically logged in [`LLM_USAGE.md`](LLM_USAGE.md) in accordance with the course's academic integrity policy.
