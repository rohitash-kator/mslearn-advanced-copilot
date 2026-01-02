from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities_spain():
    """
    Test the cities endpoint for Spain.
    
    Verifies that the endpoint returns a successful response with a list
    of cities available for Spain.
    """
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0
    # Spain has Seville in the weather data
    assert "Seville" in response.json()