from pathlib import Path
import pandas as pd
import joblib

# ------------------------------
# Paths
# ------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "random_forest_model.pkl"
COLS_PATH = BASE_DIR / "feature_columns.pkl"

_model = None
_feature_columns = None


# ------------------------------
# Load model + feature columns
# ------------------------------
def load_artifacts():
    global _model, _feature_columns

    if _model is None or _feature_columns is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError("Model file not found.")

        if not COLS_PATH.exists():
            raise FileNotFoundError("Feature columns file not found.")

        _model = joblib.load(MODEL_PATH)
        _feature_columns = joblib.load(COLS_PATH)


# ------------------------------
# Preprocess input payload
# ------------------------------
def preprocess(payload: dict) -> pd.DataFrame:
    """
    Convert incoming JSON payload into the same
    one-hot encoded structure used during training.
    """
    load_artifacts()

    df = pd.DataFrame([payload])

    # IMPORTANT:
    # Make sure these match training notebook exactly
    categorical_cols = [
        "Fuel_Type",
        "Seller_Type",
        "Transmission",
        "Car_Name"
    ]

    df_encoded = pd.get_dummies(
        df,
        columns=categorical_cols,
        drop_first=True
    )

    # Add missing columns
    for col in _feature_columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0

    # Remove extra columns and reorder
    df_encoded = df_encoded[_feature_columns]

    return df_encoded


# ------------------------------
# Predict function
# ------------------------------
def predict_price(payload: dict) -> float:
    """
    Takes request payload dict and returns predicted price.
    """
    X = preprocess(payload)
    prediction = _model.predict(X)[0]
    return float(prediction)
