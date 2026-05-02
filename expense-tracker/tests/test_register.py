def test_register_success_redirects(client):
    response = client.post("/register", data={
        "name": "Priya Nair", "email": "priya@example.com", "password": "securepass123",
    })
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_register_success_sets_session(client):
    with client:
        client.post("/register", data={
            "name": "Priya Nair", "email": "priya@example.com", "password": "securepass123",
        })
        from flask import session
        assert "user_id" in session
        assert session["user_name"] == "Priya Nair"


def test_register_blank_fields_shows_error(client):
    response = client.post("/register", data={"name": "", "email": "", "password": ""})
    assert response.status_code == 200
    assert b"All fields are required." in response.data


def test_register_short_password_shows_error(client):
    response = client.post("/register", data={
        "name": "Priya Nair", "email": "priya@example.com", "password": "short",
    })
    assert response.status_code == 200
    assert b"Password must be at least 8 characters." in response.data


def test_register_duplicate_email_shows_error(client):
    data = {"name": "Priya Nair", "email": "dup@example.com", "password": "securepass123"}
    client.post("/register", data=data)
    response = client.post("/register", data=data)
    assert response.status_code == 200
    assert b"An account with that email already exists." in response.data
