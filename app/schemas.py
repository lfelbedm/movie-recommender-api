from pydantic import BaseModel, Field, ConfigDict


class FeatureData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    user_avg_rating: float
    user_num_ratings: float
    user_rating_std: float
    movie_avg_rating: float
    movie_num_ratings: float
    movie_rating_std: float
    user_movie_diff: float
    year: float
    rating_age_days: float

    action: int = Field(0, alias="Action")
    adventure: int = Field(0, alias="Adventure")
    animation: int = Field(0, alias="Animation")
    children: int = Field(0, alias="Children")
    comedy: int = Field(0, alias="Comedy")
    crime: int = Field(0, alias="Crime")
    documentary: int = Field(0, alias="Documentary")
    drama: int = Field(0, alias="Drama")
    fantasy: int = Field(0, alias="Fantasy")
    film_noir: int = Field(0, alias="Film-Noir")
    horror: int = Field(0, alias="Horror")
    imax: int = Field(0, alias="IMAX")
    musical: int = Field(0, alias="Musical")
    mystery: int = Field(0, alias="Mystery")
    romance: int = Field(0, alias="Romance")
    sci_fi: int = Field(0, alias="Sci-Fi")
    thriller: int = Field(0, alias="Thriller")
    war: int = Field(0, alias="War")
    western: int = Field(0, alias="Western")


class PredictionResponse(BaseModel):
    like_it: int
    probability: float
