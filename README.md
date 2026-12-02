# Pytest REST API & Security Testing Suite

<img src="https://github.com/Amith-Shaik/pytest-api-security-suite/actions/workflows/tests.yml/badge.svg" alt="API Tests">

An automated REST API testing framework built with **Python**, **Pytest**, and **Requests**. The suite validates HTTP status codes, response headers, endpoint latency SLAs, JSON schema integrity, CRUD operations, and negative error handling (`404` without `5xx` leaks) against the public [JSONPlaceholder](https://jsonplaceholder.typicode.com/) REST API.

## Test Execution Results

<img src="terminal_results.png" alt="Pytest API Terminal Results" width="800">

<img src="html_report.png" alt="Pytest API HTML Report" width="800">

## Project Structure

```text
pytest-api-security-suite/
├── tests/
│   └── test_api_validation.py  # Status, header, latency, schema, CRUD & negative tests
├── conftest.py                 # Session-scoped requests.Session & base_url fixtures
├── pytest.ini                  # Test discovery & self-contained HTML report config
└── requirements.txt            # Python dependencies (pytest, requests, pytest-html)
```

## Automated Test Coverage (6/6 Passing)

| Test Case | Method & Endpoint | Type | Verification |
| :--- | :--- | :--- | :--- |
| `test_get_users_status_headers_and_latency` | `GET /users` | Health / SLA | Verifies `200 OK`, `application/json`, and latency `< 3.0s` |
| `test_users_json_schema_and_email_format` | `GET /users` | Schema | Checks required keys, integer IDs, and regex email format |
| `test_create_post_returns_201` | `POST /posts` | Functional | Verifies `201 Created` and JSON payload serialization |
| `test_update_post_put_returns_200` | `PUT /posts/1` | Functional | Confirms `200 OK` and updated resource fields |
| `test_delete_post_returns_200` | `DELETE /posts/1` | Functional | Confirms clean `200 OK` deletion response |
| `test_nonexistent_resource_returns_404_without_server_error` | `GET /posts/999999` | Negative / Security | Ensures invalid ID returns `404` cleanly (no `5xx` crash) |

## Quick Start

```bash
pip install -r requirements.txt
pytest
```

## Author

**Amith Shaik** — IT Support Professional, QA Automation & Aspiring Network Engineer (B.Tech CSE; PG Diplomas in Information Security Management & Software and Systems Testing).
