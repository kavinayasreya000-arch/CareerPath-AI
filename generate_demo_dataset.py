import csv
import random
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(
    description="Generate synthetic career assessment data."
)

parser.add_argument(
    "--output",
    default="dataset/student_career_dataset.csv"
)

args = parser.parse_args()

DATA_PATH = BASE_DIR / args.output

FEATURES = [
    "programming",
    "mathematics",
    "communication",
    "creativity",
    "analytical_thinking",
    "business_interest",
    "design_interest"
]

CAREER_PROFILES = {
    "Software Developer": [5, 4, 3, 3, 5, 2, 2],
    "Data Analyst": [4, 5, 4, 2, 5, 3, 2],
    "UI/UX Designer": [2, 2, 4, 5, 3, 2, 5],
    "Business Analyst": [2, 4, 5, 3, 4, 5, 2]
}

rng = random.Random(42)

SAMPLES_PER_CAREER = 50

rows = []
seen_profiles = set()

for career, profile in CAREER_PROFILES.items():

    generated = 0
    attempts = 0

    while generated < SAMPLES_PER_CAREER:

        attempts += 1

        if attempts > 10000:
            raise RuntimeError("Unable to generate enough unique profiles.")

        ratings = [
            max(1, min(5, rating + rng.choice([-1, 0, 0, 1])))
            for rating in profile
        ]

        profile_key = tuple(ratings)

        if profile_key in seen_profiles:
            continue

        seen_profiles.add(profile_key)

        rows.append(ratings + [career])

        generated += 1

rng.shuffle(rows)

DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

try:

    with DATA_PATH.open(
        "x",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(FEATURES + ["career"])

        writer.writerows(rows)

except FileExistsError:

    print("Dataset already exists.")
    print("Existing dataset was not overwritten.")
    print("Location:", DATA_PATH)

    raise SystemExit(0)

print("\n================================")
print("DEMO DATASET CREATED SUCCESSFULLY")
print("================================")

print("Dataset location:", DATA_PATH)

print("Total student profiles:", len(rows))

print("Career categories:", len(CAREER_PROFILES))

print("Samples per career:", SAMPLES_PER_CAREER)

print("Rating range: 1 to 5")

print("\nIMPORTANT:")

print("This dataset contains synthetic demonstration data.")

print("It does not contain real student assessment records.")

print("It must not be used to claim real-world model accuracy.")