from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

BASE_PAYLOAD = {
    "user_avg_rating": 3.5,
    "user_num_ratings": 50,
    "user_rating_std": 0.8,
    "movie_avg_rating": 3.8,
    "movie_num_ratings": 200,
    "movie_rating_std": 0.9,
    "user_movie_diff": -0.3,
    "year": 2005,
    "rating_age_days": 100,
    "Comedy": 1,
    "Drama": 1,
}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_returns_valid_response():
    response = client.post("/predict", json=BASE_PAYLOAD)
    assert response.status_code == 200
    data = response.json()
    assert data["like_it"] in (0, 1)
    assert 0.0 <= data["probability"] <= 1.0


def test_predict_with_scifi_genre():
    payload = {**BASE_PAYLOAD, "Comedy": 0, "Drama": 0, "Sci-Fi": 1, "Action": 1}
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "like_it" in data
    assert "probability" in data


def test_predict_incomplete_payload_returns_422():
    incomplete = {"user_avg_rating": 3.5}
    response = client.post("/predict", json=incomplete)
    assert response.status_code == 422
