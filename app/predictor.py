import json
from pathlib import Path

import joblib
import pandas as pd

MODEL_DIR = Path(__file__).resolve().parent.parent / "model"


class Predictor:
    def __init__(self, model_dir: Path = MODEL_DIR):
        self.model = joblib.load(model_dir / "model.joblib")
        self.scaler = joblib.load(model_dir / "scaler.joblib")
        self.pca = joblib.load(model_dir / "pca.joblib")
        metadata = json.loads((model_dir / "metadata.json").read_text())
        self.numeric_features = metadata["numeric_features"]
        self.genre_features = metadata["genre_features"]

    def predict(self, features: dict) -> dict:
        numeric_df = pd.DataFrame([{k: features[k] for k in self.numeric_features}])
        genre_df = pd.DataFrame([{k: features[k] for k in self.genre_features}])

        numeric_scaled = pd.DataFrame(
            self.scaler.transform(numeric_df),
            columns=self.numeric_features,
        )
        genre_pca = pd.DataFrame(
            self.pca.transform(genre_df),
            columns=[f"genre_pca_{i + 1}" for i in range(self.pca.n_components_)],
        )

        X = pd.concat([numeric_scaled, genre_pca], axis=1)
        probability = float(self.model.predict_proba(X)[:, 1][0])
        like_it = int(probability >= 0.5)
        return {"like_it": like_it, "probability": probability}
