def test_create_note(client):
    r = client.post("/notes", json={"title": "a", "content": "b"})
    assert r.status_code == 201
    assert r.json()["id"] == 1
    assert r.json()["title"] == "a"


def test_list_notes(client):
    client.post("/notes", json={"title": "a", "content": "b"})
    r = client.get("/notes")
    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["id"] == 1
    assert r.json()[0]["title"] == "a"


def test_get_note(client):
    client.post("/notes", json={"title": "a", "content": "b"})
    r = client.get("/notes/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1
    assert r.json()["title"] == "a"


def test_update_note(client):
    client.post("/notes", json={"title": "a", "content": "b"})
    r = client.put("/notes/1", json={"title": "c", "content": "d"})
    assert r.status_code == 200
    assert r.json()["id"] == 1
    assert r.json()["title"] == "c"


def test_delete_note(client):
    client.post("/notes", json={"title": "a", "content": "b"})
    r = client.delete("/notes/1")
    assert r.status_code == 204

    r = client.get("/notes/1")
    assert r.status_code == 404


def test_get_missing_note(client):
    r = client.get("/notes/999")
    assert r.status_code == 404


def test_create_note_missing_field(client):
    r = client.post("/notes", json={"title": "a"})
    assert r.status_code == 422
