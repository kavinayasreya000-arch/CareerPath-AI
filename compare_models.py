
import pandas as pd
from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.model_selection import (
    StratifiedKFold,
    StratifiedGroupKFold,
    cross_validate
)


# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR / "dataset" / "student_career_dataset.csv"
)

df = pd.read_csv(DATA_PATH)

print("\nOriginal Dataset Shape:", df.shape)

if df.isnull().any().any():

    raise ValueError(
        "Dataset contains missing values."
    )


# ==========================================
# 2. PREPARE DATASET
# ==========================================

# Remove repeated rows from the prototype dataset
df = df.drop_duplicates().reset_index(drop=True)

print("Dataset After Removing Duplicates:", df.shape)

X = df.drop(columns=["career"])

y = df["career"]

print("\nCareer Distribution:")
print(y.value_counts())


# ==========================================
# 3. CROSS-VALIDATION
# ==========================================

# Group identical input profiles to avoid placing
# the same profile in both training and testing folds.

groups = pd.util.hash_pandas_object(
    X,
    index=False
)

group_counts = pd.DataFrame({

    "career": y,

    "group": groups

}).groupby("career")["group"].nunique()

n_splits = min(5, int(group_counts.min()))

if n_splits < 2:

    raise ValueError(
        "Not enough unique samples for cross-validation."
    )

if groups.duplicated().any():

    cv = StratifiedGroupKFold(

        n_splits=n_splits,

        shuffle=True,

        random_state=42

    )

else:

    cv = StratifiedKFold(

        n_splits=n_splits,

        shuffle=True,

        random_state=42

    )

print("\nCross-validation folds:", n_splits)


# ==========================================
# 4. CREATE MACHINE LEARNING MODELS
# ==========================================

models = {

    "Random Forest": RandomForestClassifier(

        n_estimators=200,

        random_state=42,

        class_weight="balanced"

    ),

    "Logistic Regression": make_pipeline(

        StandardScaler(),

        LogisticRegression(

            max_iter=1000,

            random_state=42,

            class_weight="balanced"

        )

    ),

    "Dummy Baseline": DummyClassifier(

        strategy="most_frequent"

    )

}


# ==========================================
# 5. MODEL EVALUATION
# ==========================================

results = []

scoring = {

    "accuracy": "accuracy",

    "balanced_accuracy": "balanced_accuracy",

    "f1": "f1_macro"

}

for model_name, model in models.items():

    scores = cross_validate(

        model,

        X,

        y,

        groups=groups if groups.duplicated().any() else None,

        cv=cv,

        scoring=scoring,

        error_score="raise"

    )

    accuracy = scores["test_accuracy"].mean()

    accuracy_std = scores["test_accuracy"].std()

    balanced_accuracy = scores[
        "test_balanced_accuracy"
    ].mean()

    f1_score = scores["test_f1"].mean()


    results.append({

        "Model": model_name,

        "Accuracy (%)": round(accuracy * 100, 2),

        "Accuracy Std (%)": round(accuracy_std * 100, 2),

        "Balanced Accuracy (%)": round(
            balanced_accuracy * 100, 2
        ),

        "Macro F1 Score": round(f1_score, 4)

    })


# ==========================================
# 6. DISPLAY COMPARISON
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(

    by="Macro F1 Score",

    ascending=False

)

print("\n================================")
print("MACHINE LEARNING MODEL COMPARISON")
print("================================")

print(results_df.to_string(index=False))


# ==========================================
# 7. BEST PERFORMING EXPERIMENTAL MODEL
# ==========================================

best_model = results_df.iloc[0]

print("\nHighest Cross-Validation Macro F1:")

print("Model:", best_model["Model"])

print("Accuracy:", best_model["Accuracy (%)"], "%")

print("Macro F1 Score:", best_model["Macro F1 Score"])


# ==========================================
# 8. DATASET LIMITATION
# ==========================================

print("\nIMPORTANT:")

print(
    "Performance on a small prototype dataset "
    "does not establish real-world reliability."
)

print(
    "Collect larger and more representative "
    "student assessment data for further evaluation."
)
