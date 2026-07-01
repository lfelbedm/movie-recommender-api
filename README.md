# Movie Recommender API

API FastAPI que sirve un clasificador binario (¿le gustará esta película al usuario?) entrenado sobre el dataset MovieLens, como parte del curso de Especialización en MLOps.

Modelo: LDA (LinearDiscriminantAnalysis), F1 ≈ 0.73 / ROC-AUC ≈ 0.79 en test. Ver `model/metadata.json` para detalles del entrenamiento.

## Endpoints

- `GET /health` — estado del servicio.
- `POST /predict` — recibe las features de usuario/película/género y devuelve `like_it` (0/1) y `probability`.
- `GET /docs` — documentación interactiva (Swagger).

Ejemplo de request:

```bash
curl -X POST https://movie-recommender-api-smv2zfqdjq-uc.a.run.app/predict \
  -H "Content-Type: application/json" \
  -d '{
    "user_avg_rating": 3.5, "user_num_ratings": 50, "user_rating_std": 0.8,
    "movie_avg_rating": 3.8, "movie_num_ratings": 200, "movie_rating_std": 0.9,
    "user_movie_diff": -0.3, "year": 2005, "rating_age_days": 100,
    "Comedy": 1, "Drama": 1
  }'
```

Los 19 géneros son flags binarios opcionales (`Action`, `Adventure`, ..., `Western`, ver `app/schemas.py`); los no incluidos se asumen en 0.

## Correr localmente

```bash
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

## Tests

```bash
pytest -v
```

## Docker

```bash
docker build -t movie-recommender-api .
docker run -p 8000:8000 movie-recommender-api
```

## CI/CD

- **CI** (`.github/workflows/continuous-integration.yml`): en cada push/PR a `main`, corre `pytest`.
- **CD** (`cloudbuild.yaml` + trigger de Cloud Build `deploy-movie-recommender`): en cada push a `main`, construye la imagen Docker, la sube a Artifact Registry y despliega la nueva revisión en Cloud Run automáticamente.

Deploy en producción: https://movie-recommender-api-smv2zfqdjq-uc.a.run.app
