def test_signup_login_and_get_me(client):
    signup_response = client.post(
        "/auth/signup",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "password": "password123",
        },
    )
    assert signup_response.status_code == 201
    assert signup_response.json()["email"] == "alice@example.com"

    login_response = client.post(
        "/auth/login",
        json={
            "email": "alice@example.com",
            "password": "password123",
        },
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]

    me_response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert me_response.status_code == 200
    assert me_response.json()["name"] == "Alice"


def test_signup_rejects_duplicate_email(client):
    payload = {
        "name": "Bob",
        "email": "bob@example.com",
        "password": "password123",
    }

    first_response = client.post("/auth/signup", json=payload)
    assert first_response.status_code == 201

    second_response = client.post("/auth/signup", json=payload)
    assert second_response.status_code == 409


def test_signup_rejects_blank_name(client):
    response = client.post(
        "/auth/signup",
        json={
            "name": "   ",
            "email": "blank@example.com",
            "password": "password123",
        },
    )
    assert response.status_code == 422


def test_login_rejects_invalid_password(client):
    client.post(
        "/auth/signup",
        json={
            "name": "Carol",
            "email": "carol@example.com",
            "password": "password123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "carol@example.com",
            "password": "wrongpass",
        },
    )
    assert response.status_code == 401



def test_me_requires_authentication(client):
    response = client.get("/users/me")
    assert response.status_code == 401
