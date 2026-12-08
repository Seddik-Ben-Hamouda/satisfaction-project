# Glovo Review Satisfaction Project

This project studies Glovo user satisfaction using Google Play reviews and a user questionnaire. It includes data collection and cleaning scripts, review analysis, and charts.

> **Start here:** the raw and cleaned app-review datasets are included in this GitHub repository. The survey export and cleaned survey file are currently local to this working copy and are not included in a fresh clone.

## Find the data on GitHub

The project separates original data from analysis-ready data:

- [Clean reviews (`data/clean/glovo_reviews_clean.csv`)](data/clean/glovo_reviews_clean.csv) — use this file for analysis.
- [Raw reviews (`data/raw/glovo_reviews_raw.csv`)](data/raw/glovo_reviews_raw.csv) — original collected reviews before cleaning.
- `data/enquête-satisfaction/` — the local Google Form export.
- `data/clean/glovo_survey_clean.csv` — the local cleaned survey file, containing recent Glovo users prepared for analysis.

To download a CSV from GitHub, open its link, then click **Download raw file**. You can also download the whole project with Git using the instructions below.

The raw and cleaned review files each contain 6,600 reviews. The data covers October 19, 2023 through October 21, 2026. The review collector requests Glovo reviews from the Tunisia Google Play store in French, Arabic, and English.

### What is in the files?

| File | Useful columns |
|---|---|
| Raw CSV | `content` (review text), `score` (1–5 stars), `at` (date), `reviewId`, and other review details |
| Clean CSV | `content`, `text_norm` (lowercase review text), `score`, `at`, `high_satisfaction`, `n_chars`, `n_words`, `has_arabic`, and `is_repeated_text` |

`high_satisfaction` is the review label: `1` means a rating of 4 or 5 stars; `0` means 1, 2, or 3 stars. The survey asks users to rate Glovo service factors and overall satisfaction. A first survey model is available; comparing models and building a prediction interface are future steps.

## Run it from the terminal: quick steps

Open PowerShell. Run each step in order. You only need to download the project and create its environment once.

### First time: download and set up

1. **Download the project** (skip this if you already have the project folder):

   ```powershell
   git clone https://github.com/Seddik-Ben-Hamouda/satisfaction-project.git
   cd satisfaction-project
   ```

2. **Create the Python environment** (only once, from the project folder):

   ```powershell
   python -m venv venv
   ```

3. **Activate the environment** (do this whenever you open a new PowerShell window):

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   When it is active, `(venv)` appears at the start of the terminal prompt.

4. **Install the libraries** (only once, after activating the environment):

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. **Run an analysis script** to check the setup and data:

   ```powershell
   python scripts\analysis\check_arabizi.py
   ```

   To create the charts too, run:

   ```powershell
   python scripts\analysis\make_review_charts.py
   ```

### Next time: run the project again

Open PowerShell in the project folder, activate the environment, then run the script you want:

```powershell
.\venv\Scripts\Activate.ps1
python scripts\analysis\check_arabizi.py
```

Run commands from the project folder so the scripts can find the CSV files.

### Exit or re-enter the environment

- **Exit** the environment in the current terminal:

  ```powershell
  deactivate
  ```

  `(venv)` will disappear from the prompt. This does not delete the environment.
- **Re-enter** it later from the project folder:

  ```powershell
  .\venv\Scripts\Activate.ps1
  ```

## Install and run (Windows / PowerShell)

You need Git and Python 3.10 or newer. Check that they are installed:

```powershell
git --version
python --version
```

### 1. Download the project

In PowerShell, go to the folder where you want the project, then run:

```powershell
git clone https://github.com/Seddik-Ben-Hamouda/satisfaction-project.git
cd satisfaction-project
```

If you already have the project, open PowerShell in its folder instead. Run the remaining commands from the project root (the folder containing `README.md`).

### 2. Create and activate a Python environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

When activation works, `(venv)` appears at the start of the command prompt. Activate it again whenever you open a new PowerShell window.

If PowerShell says script execution is disabled, allow local scripts for your user, then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### 3. Install the project libraries

```powershell
python -m pip install -r requirements.txt
```

## View and inspect the dataset

The CSV files are in the `data` folder. You can open either one in Excel or another spreadsheet program. For a quick preview in Python, with the environment activated and PowerShell at the project root, run:

```powershell
$env:PYTHONIOENCODING="utf-8"
python -c "import pandas as pd; df=pd.read_csv('data/clean/glovo_reviews_clean.csv'); print('Rows and columns:', df.shape); print(df[['content','score','high_satisfaction']].head())"
```

The first command lets Windows display all characters in reviews. The result should show `Rows and columns: (6600, 11)` and the first five reviews with their star scores and satisfaction labels.

## Run the analysis

Run these commands from the project root, with the virtual environment activated:

```powershell
python scripts\analysis\explore_reviews.py
python scripts\analysis\explore_review_text.py
python scripts\analysis\check_arabizi.py
python scripts\analysis\make_review_charts.py
python scripts\analysis\analyze_survey.py
```

- `explore_reviews.py` prints dataset details, missing values, rating counts, and sample reviews.
- `explore_review_text.py` checks review text, duplicates, Arabic-script usage, and yearly ratings.
- `check_arabizi.py` estimates how many reviews contain words written with Latin letters and digits, then prints a sample.
- `make_review_charts.py` recreates review charts in `figures/glovo_reviews/`.
- `analyze_survey.py` summarizes survey responses and saves charts in `figures/glovo_survey/`.

Review charts are in [figures/glovo_reviews/](figures/glovo_reviews/), and survey charts are in `figures/glovo_survey/`.

There is no separate automated test suite in this repository. Running the analysis scripts above is the available way to check that the data and setup work.

## Train the three satisfaction models

The modeling scripts use `data/clean/glovo_survey_clean.csv` to predict high overall satisfaction (ratings 4-5) versus lower satisfaction (ratings 1-3). All three use the same stratified 80/20 split.

Train the Decision Tree:

```powershell
.\venv\Scripts\python.exe scripts\modeling\train_decision_tree.py
```

Train Logistic Regression:

```powershell
.\venv\Scripts\python.exe scripts\modeling\train_logistic_regression.py
```

Train the Random Forest:

```powershell
.\venv\Scripts\python.exe scripts\modeling\train_random_forest.py
```

Each script trains one model on 80% of eligible responses, prints accuracy, precision, recall, F1, and a confusion matrix for the held-out 20%, and saves its model in `models/`.

After running all three training scripts, compare them:

```powershell
.\venv\Scripts\python.exe scripts\modeling\compare_models.py
```

The comparison script prints five-fold cross-validation scores using only the training responses, reports scores on the held-out responses, and selects the model with the highest cross-validation F1. The held-out test scores are not used to select the model.

## Open the website prototype

From the project root, start a local web server:

```powershell
.\venv\Scripts\python.exe -m http.server 8000 --directory web
```

Then open `http://localhost:8000` in a browser. Press `Ctrl+C` in the terminal to stop the server. The homepage links to a survey dashboard with aggregate findings and charts. The review dashboard and prediction demo are planned next.

## Rebuild the cleaned dataset (optional)

If you intentionally want to regenerate the cleaned CSV from the raw CSV, run:

```powershell
python scripts\data\clean_reviews.py
```

This overwrites `data/clean/glovo_reviews_clean.csv`. Do not edit the CSV by hand; make any cleaning changes in the script so they can be repeated.

To rebuild the cleaned survey dataset from the form export:

```powershell
python scripts\data\clean_survey.py
```

## Collect fresh reviews (optional)

`collect_reviews.py` fetches reviews from Google Play and overwrites `data/raw/glovo_reviews_raw.csv`. This is **not needed** to use the datasets included in GitHub. The collector needs the extra `google-play-scraper` package, which is not listed in `requirements.txt`; install it only if you intend to collect reviews:

```powershell
python -m pip install google-play-scraper
python scripts\data\collect_reviews.py
```

Collected results may differ from the committed data. Review collection depends on what Google Play makes available at the time you run it.

## Project files

```text
satisfaction-project/
├── data/
│   ├── raw/                            # Original app reviews
│   ├── enquête-satisfaction/           # Google Form export
│   └── clean/                          # Clean review and survey datasets
├── figures/
│   ├── glovo_reviews/                  # Review charts
│   └── glovo_survey/                   # Survey charts
├── scripts/
│   ├── data/
│   │   ├── collect_reviews.py          # Optional Google Play collection
│   │   ├── clean_reviews.py            # Clean app-review data
│   │   └── clean_survey.py             # Clean the Google Form export
│   ├── analysis/
│   │   ├── explore_reviews.py          # Review dataset summary
│   │   ├── explore_review_text.py      # Review-text checks
│   │   ├── check_arabizi.py            # Estimate Arabizi-like text share
│   │   ├── make_review_charts.py       # Create review charts
│   │   └── analyze_survey.py           # Analyze survey and create charts
│   └── modeling/
│       ├── train_decision_tree.py      # Train the Decision Tree
│       ├── train_logistic_regression.py # Train Logistic Regression
│       ├── train_random_forest.py      # Train the Random Forest
│       └── compare_models.py           # Compare models and select one
├── models/                              # Saved trained models (generated)
├── web/
│   ├── assets/
│   │   ├── survey/                     # Branded copies of survey charts
│   │   └── glovo-logo.jpg              # User-provided logo image
│   ├── data/
│   │   └── survey_summary.json         # Aggregate survey results, no individual rows
│   ├── app.js                           # Shared navigation interaction
│   ├── index.html                       # Website overview
│   ├── styles.css                       # Responsive shared styling
│   ├── survey.html                      # Survey dashboard page
│   └── survey.js                        # Loads summary data and builds tables
├── requirements.txt                    # Python dependencies
└── README.md
```

## Common problems

| Problem | What to try |
|---|---|
| `python` is not recognized | Install Python and enable **Add Python to PATH** during setup; then reopen PowerShell. |
| The environment does not activate | From the project root, run `.\venv\Scripts\Activate.ps1`. If script execution is blocked, follow the PowerShell policy step above. |
| `ModuleNotFoundError` | Activate `venv`, then run `python -m pip install -r requirements.txt` again. |
| A script cannot find a CSV | Change to the project root (`cd satisfaction-project`) before running it. |
| Arabic text does not display correctly | In PowerShell, run `$env:PYTHONIOENCODING="utf-8"` and retry the command. |

## A few data-handling notes

- Keep file paths relative to the project, such as `data/clean/glovo_reviews_clean.csv`.
- Do not remove digits from words when cleaning review text: digits can be part of Arabizi, Arabic dialect written with Latin letters and numbers.
- The newest and oldest dates are the limits of this collected dataset; do not assume the dates represent complete periods.
