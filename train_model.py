
import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    balanced_accuracy_score
)


# ==========================================
# 1. PROJECT PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "dataset" / "student_career_dataset.csv"

MODEL_DIR = BASE_DIR / "model"
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "career_model.pkl"


# ==========================================
# 2. LOAD DATASET
# ==========================================

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}"
    )

df = pd.read_csv(DATA_PATH)

print("\n================================")
print("DATASET LOADED SUCCESSFULLY")
print("================================")

print("Dataset shape:", df.shape)

if "career" not in df.columns:

    raise ValueError(
        "Dataset must contain a 'career' column."
    )

if df.isnull().any().any():

    raise ValueError(
        "Dataset contains missing values. "
        "Clean the dataset first."
    )


# ==========================================
# 3. DATASET ANALYSIS
# ==========================================

X = df.drop("career", axis=1)

y = df["career"]

print("\nInput Features:")
print(list(X.columns))

print("\nCareer Categories:")
print(y.unique())

print("\nCareer Distribution:")
print(y.value_counts())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Dataset Rows:")
print(df.duplicated().sum())

print("\nFeature Rating Ranges:")
print(X.agg(["min", "max"]))


# ==========================================
# 4. SPLIT DATASET
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)

print("\n================================")
print("DATASET SPLIT COMPLETED")
print("================================")

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# Check repeated feature profiles across splits
overlapping_profiles = X_test.merge(
    X_train.drop_duplicates(),
    on=list(X.columns),
    how="inner"
)

print(
    "Test Samples Matching Training Profiles:",
    len(overlapping_profiles)
)


# ==========================================
# 5. TRAIN RANDOM FOREST MODEL
# ==========================================

model = RandomForestClassifier(

    n_estimators=200,

    max_depth=None,

    random_state=42,

    class_weight="balanced"

)

model.fit(X_train, y_train)

print("\n================================")
print("MODEL TRAINING COMPLETED")
print("================================")


# ==========================================
# 6. EVALUATE MODEL
# ==========================================

predictions = model.predict(X_test)

training_accuracy = model.score(
    X_train,
    y_train
)

testing_accuracy = accuracy_score(
    y_test,
    predictions
)

balanced_accuracy = balanced_accuracy_score(
    y_test,
    predictions
)

print("\n================================")
print("MODEL PERFORMANCE")
print("================================")

print(
    "Training Accuracy:",
    round(training_accuracy * 100, 2),
    "%"
)

print(
    "Testing Accuracy:",
    round(testing_accuracy * 100, 2),
    "%"
)

print(
    "Balanced Accuracy:",
    round(balanced_accuracy * 100, 2),
    "%"
)


# ==========================================
# 7. CLASSIFICATION REPORT
# ==========================================

print("\n================================")
print("CLASSIFICATION REPORT")
print("================================")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# ==========================================
# 8. CONFUSION MATRIX
# ==========================================

labels = model.classes_

cm = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

cm_df = pd.DataFrame(
    cm,
    index=labels,
    columns=labels
)

print("\n================================")
print("CONFUSION MATRIX")
print("================================")

print("Rows: Actual Careers")
print("Columns: Predicted Careers")

print(cm_df.to_string())


# ==========================================
# 9. CHECK PREDICTION CONFIDENCE
# ==========================================

if not hasattr(model, "predict_proba"):

    raise RuntimeError(
        "Model does not support predict_proba."
    )

sample_input = X_test.iloc[[0]]

sample_prediction = model.predict(
    sample_input
)[0]

probabilities = model.predict_proba(
    sample_input
)[0]

predicted_index = list(
    model.classes_
).index(sample_prediction)

confidence = probabilities[predicted_index] * 100

actual_career = y_test.iloc[0]

print("\n================================")
print("SAMPLE CAREER PREDICTION")
print("================================")

print("\nStudent Skill Ratings:")

print(sample_input.to_string(index=False))

print("\nActual Career:", actual_career)

print("Predicted Career:", sample_prediction)

print(
    "Prediction Confidence:",
    round(confidence, 2),
    "%"
)

print("\nAll Career Probabilities:")

for career, probability in zip(
    model.classes_,
    probabilities
):

    print(
        f"{career}: {probability * 100:.2f}%"
    )


# ==========================================
# 10. SAVE TRAINED MODEL
# ==========================================

model_data = {

    "model": model,

    "features": list(X.columns)

}

joblib.dump(
    model_data,
    MODEL_PATH
)

print("\n================================")
print("MODEL SAVED SUCCESSFULLY")
print("================================")

print("Saved Location:", MODEL_PATH)

print("Model Type:", type(model).__name__)

print(
    "Supports predict_proba:",
    hasattr(model, "predict_proba")
)

print("Features:", list(X.columns))

print("Career Classes:", model.classes_)


# ==========================================
# 11. VERIFY SAVED MODEL
# ==========================================

saved_data = joblib.load(MODEL_PATH)

saved_model = saved_data["model"]

saved_features = saved_data["features"]

verification_prediction = saved_model.predict(
    sample_input
)[0]

print("\n================================")
print("MODEL VERIFICATION")
print("================================")

print(
    "Supports predict_proba:",
    hasattr(saved_model, "predict_proba")
)

print("Saved Features:", saved_features)

print(
    "Verification Prediction:",
    verification_prediction
)

print(
    "Prediction Matches:",
    verification_prediction == sample_prediction
)

print("\nYou can now run your Flask application!")
