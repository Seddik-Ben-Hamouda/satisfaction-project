# Glovo Review Satisfaction Project

This project explores Glovo app reviews and their star ratings. It includes the collected CSV data, a cleaned version, Python scripts for analysis, and saved charts.

> **Start here:** the datasets are already included in this GitHub repository. You do not need to collect or download them separately to follow the analysis.

## Find the data on GitHub

Open the repository’s **data** folder:

- [Clean reviews (`data/clean/glovo_reviews_clean.csv`)](data/clean/glovo_reviews_clean.csv) — use this file for analysis.
- [Raw reviews (`data/raw/glovo_reviews_raw.csv`)](data/raw/glovo_reviews_raw.csv) — original collected reviews before cleaning.

To download a CSV from GitHub, open its link, then click **Download raw file**. You can also download the whole project with Git using the instructions below.

Both files contain 6,600 reviews. The data covers October 19, 2023 through October 21, 2026. The review collector requests Glovo reviews from the Tunisia Google Play store in French, Arabic, and English.

### What is in the files?

| File | Useful columns |
|---|---|
| Raw CSV | `content` (review text), `score` (1–5 stars), `at` (date), `reviewId`, and other review details |
| Clean CSV | `content`, `text_norm` (lowercase review text), `score`, `at`, `high_satisfaction`, `n_chars`, `n_words`, `has_arabic`, and `is_repeated_text` |

`high_satisfaction` is the project’s label: `1` means a rating of 4 or 5 stars; `0` means 1, 2, or 3 stars. The project currently contains review-analysis scripts; it does not contain a questionnaire or a trained prediction model.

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
   python check_arabizi.py
   ```

   To create the charts too, run:

   ```powershell
   python make_charts.py
   ```

### Next time: run the project again

Open PowerShell in the project folder, activate the environment, then run the script you want:

```powershell
.\venv\Scripts\Activate.ps1
python check_arabizi.py
```

Replace `check_arabizi.py` with another script name from the [analysis steps](#run-the-analysis) when needed. Run commands from the project folder so the scripts can find the CSV files.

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
python explore_reviews.py
python explore_reviews_2.py
python check_arabizi.py
python make_charts.py
```

- `explore_reviews.py` prints dataset details, missing values, rating counts, and sample reviews.
- `explore_reviews_2.py` checks review text, duplicates, Arabic-script usage, and yearly ratings.
- `check_arabizi.py` estimates how many reviews contain words written with Latin letters and digits, then prints a sample.
- `make_charts.py` recreates the charts in `figures/`.

The chart images are already included in the repository: see [figures/](figures/). Running `make_charts.py` updates those files.

There is no separate automated test suite in this repository. Running the analysis scripts above is the available way to check that the data and setup work.

## Rebuild the cleaned dataset (optional)

If you intentionally want to regenerate the cleaned CSV from the raw CSV, run:

```powershell
python clean_reviews.py
```

This overwrites `data/clean/glovo_reviews_clean.csv`. Do not edit the CSV by hand; make any cleaning changes in the script so they can be repeated.

## Collect fresh reviews (optional)

`collect_reviews.py` fetches reviews from Google Play and overwrites `data/raw/glovo_reviews_raw.csv`. This is **not needed** to use the datasets included in GitHub. The collector needs the extra `google-play-scraper` package, which is not listed in `requirements.txt`; install it only if you intend to collect reviews:

```powershell
python -m pip install google-play-scraper
python collect_reviews.py
```

Collected results may differ from the committed data. Review collection depends on what Google Play makes available at the time you run it.

## Project files

```text
satisfaction-project/
├── data/
│   ├── raw/glovo_reviews_raw.csv       # Original collected reviews
│   └── clean/glovo_reviews_clean.csv   # Cleaned analysis dataset
├── figures/                            # Saved chart images
├── check_arabizi.py                    # Estimate Arabizi-like text share
├── clean_reviews.py                    # Build the cleaned CSV
├── collect_reviews.py                  # Optional Google Play collection
├── explore_reviews.py                  # Dataset summary
├── explore_reviews_2.py                # Text and year checks
├── make_charts.py                      # Create chart images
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
