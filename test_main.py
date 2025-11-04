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


def test_cities_valid_country():
    """Test getting cities for a valid country."""
    response = client.get("/countries/Portugal/cities")
    assert response.status_code == 200
    assert sorted(response.json()) == ["Lisbon", "Porto"]
    
    response = client.get("/countries/Germany/cities")
    assert response.status_code == 200
    assert response.json() == ["Berlin"]


def test_cities_spain():
    """Test getting cities for Spain."""
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_cities_invalid_country():
    """Test getting cities for an invalid country returns 404."""
    response = client.get("/countries/InvalidCountry/cities")
    assert response.status_code == 404
    assert response.json()["detail"] == "Country 'InvalidCountry' not found"