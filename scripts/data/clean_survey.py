import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
OUTPUT = DATA_DIR / "clean" / "glovo_survey_clean.csv"

survey_files = list(DATA_DIR.glob("*/Enqu*.csv"))
if len(survey_files) != 1:
    raise FileNotFoundError(
        f"Expected one survey export under {DATA_DIR}, found {len(survey_files)}."
    )

with survey_files[0].open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.reader(file))

header, records = rows[0], rows[1:]
recent_user_index = next(
    index for index, name in enumerate(header) if name.startswith("As-tu command")
)
placeholder_index = next(
    index
    for index, name in enumerate(header)
    if "S\u00e9lectionne 3 sur cette ligne" in name
)
factor_indices = [
    index
    for index, name in enumerate(header)
    if name.startswith("Note Glovo sur chaque point")
    and index != placeholder_index
]
kept_indices = [
    index for index in range(len(header)) if index != placeholder_index
]

clean_records = []
for row in records:
    if row[recent_user_index].strip() != "Oui":
        continue

    for index in factor_indices:
        if row[index].strip() == "Peu importe":
            row[index] = ""

    clean_records.append([row[index] for index in kept_indices])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, quoting=csv.QUOTE_ALL, lineterminator="\r\n")
    writer.writerows(
        [[header[index] for index in kept_indices], *clean_records]
    )

print(f"Saved {len(clean_records)} recent-user responses to {OUTPUT}.")
