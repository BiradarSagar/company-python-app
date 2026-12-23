from app import app

def test_welcome():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Welcome to Company Application"