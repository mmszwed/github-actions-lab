from app.main import app


def test_home_page_returns_200():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"DevOps Flask Lab" in response.data


def test_health_endpoint_returns_ok():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "ok"
    assert response.json["service"] == "devops-flask-lab"


def test_info_endpoint_returns_pipeline_steps():
    client = app.test_client()

    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.json["app"] == "DevOps Flask Lab"
    assert "docker build" in response.json["pipeline"]