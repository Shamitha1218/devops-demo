from app import app

def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"

def test_notes():
    client = app.test_client()
    res = client.get("/notes")
    assert res.status_code == 200
    assert len(res.get_json()) == 1
