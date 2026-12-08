<div align="center">
  <img src="web/assets/glovo-logo.jpg" alt="Glovo logo" width="170">
  <h1>Glovo Customer Insights</h1>
  <p><strong>A student research project exploring customer satisfaction through survey responses and app reviews.</strong></p>
  <p>
    <img alt="Project" src="https://img.shields.io/badge/project-student%20research-007e68?style=for-the-badge">
    <img alt="Data sources" src="https://img.shields.io/badge/data-survey%20%2B%20reviews-00a182?style=for-the-badge">
    <img alt="Interface" src="https://img.shields.io/badge/interface-HTML%20%7C%20CSS%20%7C%20JS-ffce1c?style=for-the-badge">
  </p>
</div>

<p align="center">
  <img src="docs/images/homepage-preview.png" alt="Preview of the Glovo Customer Insights project homepage" width="100%">
</p>

<p align="center"><em>Customer feedback, made easier to understand.</em></p>

---

## Project snapshot

This project studies Glovo customer feedback from two separate sources: a survey about service experience and Google Play app reviews. It describes patterns in the available feedback and builds a small machine-learning model to predict whether a survey respondent's overall satisfaction is high or lower.

|  | Project detail |
|---|---|
| **Survey sample** | 84 cleaned responses from recent Glovo users |
| **Review sample** | 6,600 Google Play reviews |
| **Survey inputs** | Ratings across eight service areas |
| **Prediction target** | Overall satisfaction: high (4-5) or lower (1-3) |
| **Models compared** | Decision Tree, Logistic Regression, Random Forest |
| **Selected model** | Logistic Regression, selected by cross-validation F1 |

> **Scope note:** survey answers and app reviews are different types of data. They are analyzed separately and are not matched respondent by respondent.

## Research question

**Can ratings of Glovo's service areas help predict a survey respondent's overall satisfaction?**

The eight survey service ratings are the model inputs. Overall satisfaction is the outcome being predicted. The purpose is to explore whether these ratings carry useful predictive information—not to establish that a service factor causes satisfaction to change.

## Data and analysis

### Survey: service experience

The cleaned survey dataset, [`glovo_survey_clean.csv`](data/clean/glovo_survey_clean.csv), contains 84 recent-user responses. It includes an overall satisfaction score, eight service-factor ratings, and answers about delivery habits and future intentions.

Descriptive analysis summarizes the satisfaction distribution, average service ratings, respondent groups, and relationships between service ratings and overall satisfaction. Four charts are available in [`figures/glovo_survey/`](figures/glovo_survey/).

### Google Play reviews: app feedback

The cleaned reviews dataset, [`glovo_reviews_clean.csv`](data/clean/glovo_reviews_clean.csv), contains 6,600 reviews. The analysis explores star ratings, review activity over time, review length, writing scripts, Arabizi-like text, and frequently used words. Review charts are available in [`figures/glovo_reviews/`](figures/glovo_reviews/).

The reviews provide a separate view of customer feedback. They are not used to train the survey satisfaction model because review text and star scores do not have the same input columns as the survey's eight service ratings.

## Survey findings

| Finding | Result |
|---|---:|
| Average overall satisfaction | **3.39 / 5** |
| High satisfaction (overall rating 4-5) | **44 respondents** |
| Lower satisfaction (overall rating 1-3) | **40 respondents** |
| Highest average service rating | **App usability: 3.92 / 5** |
| Lowest average service rating | **Refunds and complaints: 2.77 / 5** |

Among respondents who answered the recent-order-problem question, the average satisfaction was **3.75 / 5** for those reporting no problem and **3.07 / 5** for those reporting a problem. This is an association in this survey sample, not proof that the problem caused a lower score.

The strongest Spearman associations with overall satisfaction were **customer service (0.76)** and **food condition (0.73)**. Correlation describes how ratings moved together; it does not demonstrate cause and effect.

## Predictive modelling

Three classifiers were compared using the survey dataset:

- **Decision Tree** — makes predictions through a sequence of simple rating-based rules.
- **Logistic Regression** — estimates how the input ratings relate to the probability of high satisfaction.
- **Random Forest** — combines many decision trees to produce a prediction.

The data was split into **67 training responses** and **17 held-out test responses**, with both satisfaction groups represented in each split. Five-fold cross-validation was used on the training portion. The model was selected by its average cross-validation F1 score; the held-out test scores were not used to choose the winner.

### Cross-validation on the training responses

Scores show the mean and standard deviation across five folds. A higher score is better; the variation helps show how much results differed between folds.

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 0.75 ± 0.10 | 0.77 ± 0.15 | 0.80 ± 0.11 | 0.77 ± 0.08 |
| **Logistic Regression** | **0.87 ± 0.09** | **0.85 ± 0.09** | **0.91 ± 0.07** | **0.88 ± 0.08** |
| Random Forest | 0.82 ± 0.03 | 0.84 ± 0.09 | 0.83 ± 0.11 | 0.83 ± 0.04 |

### Held-out test results

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Decision Tree | 0.65 | 0.71 | 0.56 | 0.62 |
| Logistic Regression | 0.71 | 0.70 | 0.78 | 0.74 |
| Random Forest | **0.76** | 0.73 | **0.89** | **0.80** |

**Selection:** Logistic Regression was selected because its cross-validation F1 (**0.88**) was the highest. Random Forest had the highest F1 on the 17 held-out responses (**0.80**). Since the held-out group is small, these test scores are an initial estimate and may change with more data.

**Metric note:** precision answers “when the model predicts high satisfaction, how often is it right?” Recall answers “of the truly high-satisfaction responses, how many did it find?” F1 combines precision and recall into one score.

## Project interface

The website prototype uses the supplied Glovo logo and its yellow-and-teal visual palette. It currently includes:

- A project homepage that introduces the two data sources and selected model.
- A survey dashboard with satisfaction charts, service-rating averages, respondent-group comparisons, and correlation results.
- Aggregate survey data for the interface, without displaying individual answers or written comments.

The review dashboard and an interactive prediction demo are planned extensions. The interface is an educational project prototype, not an official Glovo service.

## Limitations and interpretation

- The survey has **84 responses**, with only **17** in the held-out test group. Performance estimates are therefore uncertain and may not generalize to all Glovo users.
- Survey results reflect respondents' opinions and may not represent every customer or market.
- The project contains customer feedback, not Glovo's internal order, delivery-time, refund, or operational records.
- Correlations and group differences show associations in this sample; they do not prove causes.
- Predictions are for an educational demonstration and should not be used for operational decisions.
- The website presents aggregates rather than individual survey responses or personal comments.

## Project structure

```text
data/
├── raw/                         # Original Google Play reviews
├── clean/                       # Clean review and survey datasets
└── enquête-satisfaction/        # Original survey export
figures/
├── glovo_reviews/               # Review analysis charts
└── glovo_survey/                # Survey analysis charts
scripts/
├── data/                        # Collection and cleaning
├── analysis/                    # Review and survey exploration
└── modeling/                    # Three model trainers and comparison
web/
├── index.html                   # Project homepage
├── survey.html                  # Survey insights dashboard
├── data/                        # Aggregate dashboard summary
└── assets/                      # Logo and branded charts
docs/
└── images/                      # README project screenshots
```

## Built with

**Python** · **pandas** · **scikit-learn** · **Matplotlib** · **HTML** · **CSS** · **JavaScript** · **JSON**

<div align="center">
  <sub>Independent student work · Not affiliated with or endorsed by Glovo</sub>
</div>
