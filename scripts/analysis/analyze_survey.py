from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "clean" / "glovo_survey_clean.csv"
FIGURES_DIR = ROOT / "figures" / "glovo_survey"

df = pd.read_csv(DATA_FILE, keep_default_na=False)
factor_columns = [
    column for column in df.columns if column.startswith("Note Glovo sur chaque point")
]
satisfaction_column = next(
    column for column in df.columns if column.startswith("Globalement")
)

if len(factor_columns) != 8:
    raise ValueError(f"Expected 8 survey factor columns, found {len(factor_columns)}.")

factor_labels = [
    "Delivery speed",
    "Order accuracy",
    "Food condition",
    "Price and fees",
    "Customer service",
    "Refunds and complaints",
    "Courier behavior",
    "App usability",
]
factors = df[factor_columns].apply(pd.to_numeric, errors="coerce")
factors.columns = factor_labels
satisfaction = pd.to_numeric(df[satisfaction_column], errors="coerce")

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

print(f"Recent Glovo users: {len(df)}")
print(
    "Overall satisfaction:",
    satisfaction.value_counts().sort_index().to_dict(),
    f"(mean={satisfaction.mean():.2f}/5, median={satisfaction.median():.1f})",
)

factor_summary = pd.DataFrame(
    {
        "valid_n": factors.count(),
        "mean": factors.mean().round(2),
        "median": factors.median(),
        "ratings_1_or_2": factors.le(2).sum(),
        "ratings_4_or_5": factors.ge(4).sum(),
    }
)
print("\nFactor ratings:")
print(factor_summary.to_string())

profile_columns = {
    "Age": df.iloc[:, 3],
    "Delivery frequency": df.iloc[:, 2],
    "Recent order problem": df.iloc[:, 12],
}
print("\nMean satisfaction by respondent group:")
for label, groups in profile_columns.items():
    summary = pd.DataFrame(
        {"satisfaction": satisfaction, "group": groups}
    ).groupby("group", dropna=False)["satisfaction"].agg(["count", "mean"])
    summary["mean"] = summary["mean"].round(2)
    print(f"\n{label}:")
    print(summary.to_string())

association_rows = []
for label in factor_labels:
    paired = factors[label].notna() & satisfaction.notna()
    association_rows.append(
        {
            "factor": label,
            "valid_n": int(paired.sum()),
            "spearman_rho": factors.loc[paired, label]
            .corr(satisfaction.loc[paired], method="spearman"),
        }
    )
associations = pd.DataFrame(association_rows).sort_values(
    "spearman_rho", ascending=False
)
associations["spearman_rho"] = associations["spearman_rho"].round(2)
print("\nSpearman association with overall satisfaction:")
print(associations.to_string(index=False))

for label, column in [
    ("Recommendation", df.iloc[:, 13]),
    ("Intention to continue", df.iloc[:, 14]),
]:
    print(f"\n{label}:")
    print(column.value_counts().to_string())

comments = df.iloc[:, 16].astype(str).str.strip()
comments = comments[comments.ne("")]
print(f"\nOptional comments ({len(comments)}):")
for comment in comments:
    print(f"- {comment.replace(chr(10), ' ')[:200]}")

satisfaction_counts = satisfaction.value_counts().reindex(range(1, 6), fill_value=0)
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(satisfaction_counts.index, satisfaction_counts.values, color="#2e86c1")
ax.bar_label(bars, padding=3)
ax.set(xticks=range(1, 6), xlabel="Satisfaction rating", ylabel="Respondents")
ax.set_title("Overall satisfaction with Glovo")
fig.tight_layout()
fig.savefig(FIGURES_DIR / "01_overall_satisfaction.png", dpi=150)
plt.close(fig)

factor_means = factors.mean().sort_values()
factor_n = factors.count().reindex(factor_means.index)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(factor_means.index, factor_means.values, color="#2e86c1")
ax.bar_label(
    bars,
    labels=[
        f"{mean:.1f}/5  (n={count})"
        for mean, count in zip(factor_means.values, factor_n.values)
    ],
    padding=4,
)
ax.set(xlim=(0, 5), xlabel="Mean rating (1 = very poor, 5 = excellent)")
ax.set_title("Average ratings of Glovo service factors")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES_DIR / "02_factor_ratings.png", dpi=150)
plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(16, 5.5))
profile_specs = [
    (
        df.iloc[:, 3].map(
            {
                "Moins de 20 ans": "Under 20",
                "20-25 ans": "20–25",
                "26-35 ans": "26–35",
                "36 ans et plus": "36+",
            }
        ),
        ["Under 20", "20–25", "26–35", "36+"],
        "Age group",
    ),
    (
        df.iloc[:, 2].map(
            {
                "Rarement": "Rarely",
                "Quelques fois par mois": "A few times/month",
                "Toutes les semaines ou plus": "Weekly or more",
            }
        ),
        ["Rarely", "A few times/month", "Weekly or more"],
        "Food-delivery frequency",
    ),
    (
        df.iloc[:, 12].map({"Non": "No", "Oui": "Yes"}),
        ["No", "Yes"],
        "Order problem in last 3 months",
    ),
]

for ax, (groups, order, title) in zip(axes, profile_specs):
    profile = pd.DataFrame({"group": groups, "satisfaction": satisfaction})
    summary = profile.groupby("group")["satisfaction"].agg(["mean", "count"])
    summary = summary.reindex([group for group in order if group in summary.index])
    bars = ax.bar(summary.index, summary["mean"], color="#2e86c1")
    ax.bar_label(
        bars,
        labels=[
            f"{mean:.1f} (n={count})"
            for mean, count in zip(summary["mean"], summary["count"])
        ],
        padding=3,
    )
    ax.set(title=title, ylim=(0, 5), ylabel="Mean satisfaction (1–5)")
    ax.tick_params(axis="x", labelrotation=15, labelsize=9)
    ax.grid(axis="y", alpha=0.25)

fig.suptitle("Satisfaction across respondent groups")
fig.subplots_adjust(bottom=0.24, top=0.82, wspace=0.35)
fig.savefig(FIGURES_DIR / "03_satisfaction_by_group.png", dpi=150)
plt.close(fig)

plot_associations = associations.sort_values("spearman_rho")
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(
    plot_associations["factor"],
    plot_associations["spearman_rho"],
    color="#2e86c1",
)
ax.bar_label(
    bars,
    labels=[
        f"{rho:.2f} (n={count})"
        for rho, count in zip(
            plot_associations["spearman_rho"], plot_associations["valid_n"]
        )
    ],
    padding=4,
)
ax.set(xlim=(0, 1), xlabel="Spearman correlation with satisfaction")
ax.set_title("Service-factor ratings associated with overall satisfaction")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES_DIR / "04_factor_satisfaction_association.png", dpi=150)
plt.close(fig)

print(f"\nSurvey charts saved in {FIGURES_DIR}.")
