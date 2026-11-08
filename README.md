# FIFA 22 Career Mode: Player Profiles and Squad Building

**Course:** CSC17104 — Programming for Data Science  
**Institution:** Faculty of Information Technology, University of Science, VNU-HCM  

---

## Overview

This repository contains our end-to-end data science project analyzing player ratings, financial indicators, and skill profiles in **FIFA 22** (EA Sports). 

By diving into the data behind Career Mode, we aim to answer practical questions for football gamers and tactical managers: how to unearth high-potential wonderkids before their breakout, build wage-efficient squads, identify truly versatile utility players, and understand the real financial impact of international reputation and foreign player recruitment.

---

## Team & Work Allocation

| Student ID | Full Name | Member | Assigned Questions |
|:---:|---|:---:|---|
| **24120040** | **Dương Hoài Đức** | Thành viên A | **Question 1 (ML):** Predicting high-potential U21 wonderkids<br>**Question 4:** Profiling players for high-intensity pressing tactics |
| **24120237** | **Nguyễn Đình Tuấn** | Thành viên B | **Question 2:** Squad quality vs. wage bill efficiency<br>**Question 3:** Positional versatility across tactical roles |
| **24120230** | **Dương Danh Toàn** | Thành viên C | **Question 6:** International reputation and wage premiums<br>**Question 7:** Domestic vs. foreign player wage disparities |

---

## Dataset

* **Source:** [FIFA 22 Complete Player Dataset on Kaggle](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset) by Stefano Leone, scraped directly from [SoFIFA](https://sofifa.com).
* **Scale:** 19,239 player records and 110 attributes.
* **License:** **CC0: Public Domain** (free for academic and educational exploration).
* **Primary Key:** `sofifa_id` (unique player ID).
* **Data Nature:** All attributes and finances (`value_eur`, `wage_eur`) are simulated in-game numbers designed for gameplay balance, not real-life match events or official contracts.

---

## Research Questions

### Question 1 (Machine Learning) — Scouting U21 Hidden Gems
* **Focus:** Build a leakage-free classification pipeline to predict which U21 players possess exceptionally high future potential relative to their current age and baseline overall rating.
* **Lead:** Dương Hoài Đức (Thành viên A)

### Question 2 — Squad Quality vs. Wage Efficiency
* **Focus:** Aggregate composite team quality metrics against total wage expenditures to discover which clubs punch well above their financial weight in Career Mode.
* **Lead:** Nguyễn Đình Tuấn (Thành viên B)

### Question 3 — Positional Versatility and Rating Drop-offs
* **Focus:** Reshape multi-position ratings to measure how comfortably players can adapt to secondary tactical roles without suffering significant performance penalties.
* **Lead:** Nguyễn Đình Tuấn (Thành viên B)

### Question 4 — Optimal Profiles for High-Intensity Pressing
* **Focus:** Construct a composite pressing index (stamina, aggression, sprint speed, acceleration) to pinpoint players best equipped to sustain high-tempo pressure across different positions.
* **Lead:** Dương Hoài Đức (Thành viên A)

### Question 6 — The Cost of International Reputation
* **Focus:** Investigate whether higher international reputation tiers command an unjustified wage premium once we control for player age, position, league level, and actual in-game ability.
* **Lead:** Dương Danh Toàn (Thành viên C)

### Question 7 — Domestic vs. Foreign Player Wage Dynamics
* **Focus:** Combine external nationality-to-league data to assess whether foreign recruits face systemic wage differences compared to equivalent domestic players in the same league.
* **Lead:** Dương Danh Toàn (Thành viên C)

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
│   ├── questions.md                    # Detailed research question notes
│   └── handoff/                        # Internal team handoffs and checklists
├── data/
│   ├── raw/                            # players_22.csv (downloaded locally, not committed)
│   └── processed/                      # Intermediate data and lookup tables
├── src/                                # Reusable Python utility modules
│   ├── __init__.py
│   └── utils.py                        # Logging, table validation, and summary helpers
├── notebooks/
│   ├── 001_data_collection.ipynb       # Data provenance, collection, and storage verification
│   ├── 01_collection_exploration.ipynb # Exploratory data analysis (EDA) and quality audit
│   ├── 02_analysis.ipynb               # Statistical analyses for questions 2, 3, 4, 6, and 7
│   └── 03_ml_question.ipynb            # End-to-end ML pipeline for question 1
└── slides.pdf                          # Presentation slides (added for final submission)
```

---

## Reproducing the Pipeline

Follow these steps from the `fifa_22_players/` directory to reproduce all analyses from scratch:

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
Execute the notebooks in logical sequence:
1. **Data Collection & Provenance:** `notebooks/001_data_collection.ipynb` (verifies file integrity, source licenses, and download state).
2. **Data Exploration (EDA):** `notebooks/01_collection_exploration.ipynb` (examines distributions, missing values, wage floors, and initial correlations).
3. **Statistical & Question Analysis:** `notebooks/02_analysis.ipynb` (implements the preprocessing, plotting, and statistical tests for questions 2, 3, 4, 6, and 7).
4. **Machine Learning Model:** `notebooks/03_ml_question.ipynb` (executes the stratified CV pipeline, baseline comparison, and feature importance analysis for question 1).

---

## Academic Integrity & LLM Usage

* All generative AI tools (ChatGPT, Claude, Gemini) used during this project serve exclusively as pedagogical tutors for understanding technical concepts, debugging error messages, and reviewing documentation.
* Major AI prompts and their adaptations are systematically logged in [`LLM_USAGE.md`](LLM_USAGE.md) in accordance with the course's academic integrity policy.
