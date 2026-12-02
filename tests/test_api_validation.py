import re


def test_get_users_status_headers_and_latency(api_client, base_url):
    """Verify HTTP 200, JSON content-type, and sub-3s response latency."""
    resp = api_client.get(f"{base_url}/users", timeout=10)

    assert resp.status_code == 200
    assert "application/json" in resp.headers.get("Content-Type", "")
    assert resp.elapsed.total_seconds() < 3.0


def test_users_json_schema_and_email_format(api_client, base_url):
    """Validate required schema keys, types, and email format across all users."""
    resp = api_client.get(f"{base_url}/users", timeout=10)
    users = resp.json()

    assert isinstance(users, list)
    assert len(users) >= 10

    required_keys = {"id", "name", "username", "email", "address", "phone"}
    email_regex = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    for user in users:
        assert required_keys.issubset(user.keys())
        assert isinstance(user["id"], int)
        assert email_regex.match(user["email"])


def test_create_post_returns_201(api_client, base_url):
    """Verify POST /posts creates a resource and echoes payload fields."""
    payload = {
        "title": "API Automation Health Check",
        "body": "Validating REST POST creation and JSON serialization.",
        "userId": 1,
    }
    resp = api_client.post(f"{base_url}/posts", json=payload, timeout=10)
    data = resp.json()

    assert resp.status_code == 201
    assert data["title"] == payload["title"]
    assert data["userId"] == 1
    assert "id" in data


def test_update_post_put_returns_200(api_client, base_url):
    """Verify PUT /posts/1 updates an existing resource cleanly."""
    payload = {
        "id": 1,
        "title": "Updated API Check Title",
        "body": "Updated payload body",
        "userId": 1,
    }
    resp = api_client.put(f"{base_url}/posts/1", json=payload, timeout=10)
    data = resp.json()

    assert resp.status_code == 200
    assert data["title"] == "Updated API Check Title"


def test_delete_post_returns_200(api_client, base_url):
    """Verify DELETE /posts/1 returns HTTP 200."""
    resp = api_client.delete(f"{base_url}/posts/1", timeout=10)
    assert resp.status_code == 200


def test_nonexistent_resource_returns_404_without_server_error(api_client, base_url):
    """Negative test: ensure invalid resource IDs return 404, never 5xx."""
    resp = api_client.get(f"{base_url}/posts/999999", timeout=10)

    assert resp.status_code == 404
    assert resp.json() == {}
