import pytest

from utils.data_reader import read_json

pytestmark = [pytest.mark.api, pytest.mark.regression]


def json_object(response, status):
    assert response.status_code == status
    assert response.headers["Content-Type"].split(";")[0].lower() == "application/json"
    body = response.json()
    assert isinstance(body, dict)
    return body


def assert_post_fields(post):
    for key, expected_type in {"id": int, "userId": int, "title": str, "body": str}.items():
        assert key in post
        assert type(post[key]) is expected_type, f"Tipo inesperado para {key}"


@pytest.mark.smoke
def test_api_001_get_existing_post(api_request):
    post = json_object(api_request("GET", "/posts/1"), 200)
    assert_post_fields(post)
    assert post["id"] == post["userId"] == 1
    assert post["title"].strip()
    assert post["body"].strip()


@pytest.mark.parametrize(
    "payload", read_json("api_posts.json"), ids=lambda item: f'API-002-user-{item["userId"]}'
)
def test_create_post_echoes_data_with_simulated_id(api_request, payload):
    post = json_object(api_request("POST", "/posts", json=payload), 201)
    assert_post_fields(post)
    assert post["id"] == 101
    assert {key: post[key] for key in payload} == payload


def test_api_003_delete_post_is_simulated(api_request):
    assert json_object(api_request("DELETE", "/posts/1"), 200) == {}
    post = json_object(api_request("GET", "/posts/1"), 200)
    assert_post_fields(post)
    assert post["id"] == 1


def test_api_005_get_missing_post_returns_not_found(api_request):
    assert json_object(api_request("GET", "/posts/999999"), 404) == {}
