"""Train a small Random Forest using the cleaned Glovo survey."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "clean" / "glovo_survey_clean.csv"
MODEL_FILE = ROOT / "models" / "random_forest.joblib"
SATISFACTION_THRESHOLD = 4


def main() -> None:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Survey data not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE, keep_default_na=False)
    feature_columns = [
        column
        for column in df.columns
        if column.startswith("Note Glovo sur chaque point")
    ]
    target_columns = [
        column for column in df.columns if column.startswith("Globalement")
    ]
    if len(feature_columns) != 8 or len(target_columns) != 1:
        raise ValueError("Expected 8 service ratings and 1 overall-satisfaction column.")

    target_column = target_columns[0]
    satisfaction = pd.to_numeric(df[target_column], errors="coerce")
    valid_rows = satisfaction.notna()
    if not valid_rows.any():
        raise ValueError("No overall-satisfaction answers were found.")
    if not satisfaction.loc[valid_rows].isin([1, 2, 3, 4, 5]).all():
        raise ValueError("Overall satisfaction ratings must be from 1 to 5.")

    features = df.loc[valid_rows, feature_columns].apply(
        pd.to_numeric,
        errors="coerce",
    )
    invalid_ratings = features.notna() & ~features.isin([1, 2, 3, 4, 5])
    if invalid_ratings.any().any():
        raise ValueError("Service ratings must be from 1 to 5.")

    target = (satisfaction.loc[valid_rows] >= SATISFACTION_THRESHOLD).astype(int)
    if target.nunique() != 2:
        raise ValueError("Training data must include both satisfaction groups.")

    X_train, X_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
        stratify=target,
    )

    model = make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestClassifier(
            n_estimators=100,
            max_depth=3,
            random_state=42,
        ),
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {
            "model": model,
            "feature_columns": feature_columns,
            "target_column": target_column,
            "satisfaction_threshold": SATISFACTION_THRESHOLD,
        },
        MODEL_FILE,
    )

    print(f"Training data: {DATA_FILE.relative_to(ROOT)}")
    print(f"Training responses: {len(y_train)}")
    print(f"Test responses: {len(y_test)}")
    print("Test metrics:")
    print(f"Accuracy:  {accuracy_score(y_test, predictions):.2f}")
    print(f"Precision: {precision_score(y_test, predictions, zero_division=0):.2f}")
    print(f"Recall:    {recall_score(y_test, predictions, zero_division=0):.2f}")
    print(f"F1-score:  {f1_score(y_test, predictions, zero_division=0):.2f}")
    print("\nConfusion matrix (rows=actual, columns=predicted; lower, high):")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print("\nModel: Random Forest (100 trees, maximum depth 3)")
    print(f"Saved model to: {MODEL_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
