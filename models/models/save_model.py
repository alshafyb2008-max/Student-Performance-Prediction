
import joblib
from pathlib import Path


def save_trained_model(model):

    model_dir = Path(__file__).resolve().parent.parent / "saved_models"

    model_dir.mkdir(parents=True, exist_ok=True)

    model_path = model_dir / "student_performance_model.pkl"

    joblib.dump(model, model_path)

    print(f"\nModel saved successfully at: {model_path}")
