from fastapi.testclient import TestClient

from dugout.api import app

client = TestClient(app)


def test_health_is_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_players_filter_returns_only_bowlers():
    response = client.get("/players?role=BOWL")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert all(p["role"] == "BOWL" for p in data)


def test_unknown_player_is_404():
    response = client.get("/players/P999")
    assert response.status_code == 404


def test_a_legal_team_is_registered(legal_body):
    response = client.post("/teams", json=legal_body)
    assert response.status_code == 201
    created = response.json()
    assert created["credits_left"] >= 0

    team_id = created["team_id"]
    fetch = client.get(f"/teams/{team_id}")
    assert fetch.status_code == 200
    assert fetch.json()["team_id"] == team_id


def test_a_franchise_heavy_team_is_refused(franchise_heavy_body):
    response = client.post("/teams", json=franchise_heavy_body)
    assert response.status_code == 400
    assert "franchise" in str(response.json()).lower()


def test_an_unknown_player_id_in_a_team_is_404(legal_body):
    bad_body = dict(legal_body)
    bad_body["player_ids"] = list(legal_body["player_ids"])
    bad_body["player_ids"][-1] = "P999"
    response = client.post("/teams", json=bad_body)
    assert response.status_code == 404


def test_a_team_that_was_never_registered_is_404():
    response = client.get("/teams/9999")
    assert response.status_code == 404
