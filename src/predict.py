
import joblib
import pandas as pd
from pathlib import Path
from src.input_validation import validate_student_data


ROOT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT_DIR / "models" / "saved_models" / "student_performance_model.pkl"


def load_model():
    return joblib.load(MODEL_PATH)


def predict_student_score(student_data):
    validate_student_data(student_data)

    model = load_model()

    student_df = pd.DataFrame([student_data])

    student_df = pd.get_dummies(
        student_df,
        columns=["internet_access", "study_method"],
        dtype=int
    )

    student_df = student_df.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    prediction = model.predict(student_df)[0]

# Keep predicted score within valid range
    prediction = max(0, min(100, prediction))

    return round(prediction, 2)