import pytest
from main import app

@pytest.fixture
def client():
    return app.test_client()

def test_distance_valid(client):
    response = client.post("/distance", json = {"a" : [3,4], "b" : [0,0]})
    assert response.status_code == 200
    assert response.json["result"] == 5

def test_empty_json(client):
    response = client.post("/distance", json = {})
    assert response.status_code == 400
    assert "error" in response.json
    

def test_missing_field(client):
    response = client.post("/distance", json = {"a":[1,2]})
    assert response.status_code == 400
    assert "error" in response.json
    
def test_missing_json(client):
    response = client.post("/distance")
    assert response.status_code == 400
    assert "error" in response.json 

def test_unequal_length_b(client):
    response = client.post("/distance", json = {"a":[1,2,3], "b": [1,5]})
    assert response.status_code == 400
    assert "data" in response.json["error"].lower()

def test_unequal_length_a(client):
    response = client.post("/distance", json = {"a":[1,2,3], "b": [1,5,56,9]})
    assert response.status_code == 400
    assert "data" in response.json["error"].lower()

def test_non_numeric(client):
    response = client.post("/distance", json = {"a":[1,2,4], "b": ["n",True,False]})
    assert response.status_code == 400
    assert "number" in response.json["error"].lower()
    

    