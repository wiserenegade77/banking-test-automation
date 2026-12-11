import logging

import pytest

logger = logging.getLogger(__name__)


@pytest.mark.parametrize(("user_id", "status"), [(1, 200), (2, 200), (10, 200), (9999, 404)])
def test_get_user(api_client, user_id, status):

    api_response = api_client.request("GET", f"/users/{user_id}")
    assert api_response.status_code == status
    if api_response.status_code == 200:
        header = api_response.headers
        assert header["Content-Type"].split(";")[0].strip().lower() == "application/json"
        dict_data = api_response.json()
        assert dict_data["id"] == user_id
        assert dict_data["email"]
        assert isinstance(dict_data["email"], str)
        assert "@" in dict_data["email"]
        assert isinstance(dict_data["address"], dict)
        assert "city" in dict_data["address"]
        assert "zipcode" in dict_data["address"]
        logger.info("Address: %s", dict_data["address"])


def test_create_post(api_client):
    payload = {"title": "API Automation", "body": "Learning Python Requests", "userId": 1}

    api_post_response = api_client.request("POST", "/posts", data=payload)
    logger.info("Response POST: %s", api_post_response)
    logger.info("Response json POST: %s", api_post_response.json())


def test_update_post(api_client):
    payload = {
        "id": 1,
        "title": "Updated API Automation",
        "body": "Learning PUT requests",
        "userId": "1",
    }
    response_get = api_client.request("GET", "/posts/1")
    logger.info("Response json GET: %s", response_get.json())

    response = api_client.request("PUT", "/posts/1", data=payload)
    logger.info("Response json PUT: %s", response.json())

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]


def test_patch_data(api_client):
    payload = {
        "username": "Wiserenegade",
        "company": {
            "name": "We Work",
            "catchPhrase": "Multi-layered client-server neural-net",
            "bs": "harness real-time e-markets",
        },
    }

    api_response = api_client.request("GET", "/users/1")
    logger.info("Response json GET: %s", api_response.json())

    api_patch_response = api_client.request("PATCH", "/users/1", data=payload)
    logger.info("Response json PUT: %s", api_patch_response.json())


def test_delete_data(api_client):
    api_response = api_client.request("GET", "/users/1")
    logger.info("Response json GET: %s", api_response.json())

    delete_response = api_client.request("DELETE", "/users/1")
    assert delete_response.status_code == 200

    logger.info("Delete Status Code: %s", delete_response.status_code)
    logger.info("Deleted Body: %s", delete_response.text)
