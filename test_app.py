from app import app


def test_hola_mundo():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hola Mundo" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}