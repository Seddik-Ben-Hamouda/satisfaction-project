"""Compare the three saved survey models using cross-validation and a test split."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "clean" / "glovo_survey_clean.csv"
MODEL_DIR = ROOT / "models"
SELECTED_MODEL_FILE = MODEL_DIR / "best_satisfaction_model.joblib"
SATISFACTION_THRESHOLD = 4
SCORING = ("accuracy", "precision", "recall", "f1")
MODEL_FILES = {
    "Decision Tree": MODEL_DIR / "decision_tree.joblib",
    "Logistic Regression": MODEL_DIR / "logistic_regression.joblib",
    "Random Forest": MODEL_DIR / "random_forest.joblib",
}


def load_data():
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
        raise ValueError("Data must include both satisfaction groups.")

    return features, target, feature_columns, target_column


def load_model_bundle(
    name: str,
    model_file: Path,
    feature_columns: list[str],
    target_column: str,
) -> dict:
    if not model_file.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_file}. "
            "Run all three train_*.py scripts first."
        )

    bundle = joblib.load(model_file)
    required_keys = {
        "model",
        "feature_columns",
        "target_column",
        "satisfaction_threshold",
    }
    if not isinstance(bundle, dict) or not required_keys.issubset(bundle):
        raise ValueError(f"Unexpected model file format: {model_file}")
    if bundle["feature_columns"] != feature_columns:
        raise ValueError(f"{name} was trained with different survey columns.")
    if bundle["target_column"] != target_column:
        raise ValueError(f"{name} was trained with a different target column.")
    if bundle["satisfaction_threshold"] != SATISFACTION_THRESHOLD:
        raise ValueError(f"{name} uses a different satisfaction threshold.")
    return bundle


def main() -> None:
    features, target, feature_columns, target_column = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
        stratify=target,
    )
    cross_validation = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    results = {}
    bundles = {}
    for name, model_file in MODEL_FILES.items():
        bundle = load_model_bundle(
            name,
            model_file,
            feature_columns,
            target_column,
        )
        bundles[name] = bundle
        scores = cross_validate(
            bundle["model"],
            X_train,
            y_train,
            cv=cross_validation,
            scoring=SCORING,
            error_score="raise",
        )
        cv_metrics = {
            metric: (
                float(scores[f"test_{metric}"].mean()),
                float(scores[f"test_{metric}"].std()),
            )
            for metric in SCORING
        }
        predictions = bundle["model"].predict(X_test)
        test_metrics = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(y_test, predictions, zero_division=0),
            "recall": recall_score(y_test, predictions, zero_division=0),
            "f1": f1_score(y_test, predictions, zero_division=0),
        }
        results[name] = {"cv": cv_metrics, "test": test_metrics}

    print(f"Training responses: {len(y_train)}")
    print(f"Held-out test responses: {len(y_test)}")
    print("Model comparison:")
    for name, result in results.items():
        print(f"\n{name}")
        print("  5-fold cross-validation on training responses:")
        for metric, (mean, std) in result["cv"].items():
            print(f"    {metric}: {mean:.2f} +/- {std:.2f}")
        print("  Held-out test responses:")
        for metric, score in result["test"].items():
            print(f"    {metric}: {score:.2f}")
        predictions = bundles[name]["model"].predict(X_test)
        print("  Confusion matrix (rows=actual, columns=predicted; lower, high):")
        print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    best_name = max(
        results,
        key=lambda name: results[name]["cv"]["f1"][0],
    )
    best_bundle = bundles[best_name]
    best_bundle["selection_method"] = (
        "Highest mean 5-fold CV F1 on training responses"
    )
    best_bundle["cv_metrics"] = results[best_name]["cv"]
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_bundle, SELECTED_MODEL_FILE)

    print(f"\nSelected model by training cross-validation F1: {best_name}")
    print(f"Saved selected model to: {SELECTED_MODEL_FILE.relative_to(ROOT)}")
    print(
        "The held-out test scores are reported for comparison; "
        "they were not used to select the model."
    )


if __name__ == "__main__":
    main()
