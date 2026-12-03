import pytest
from helpers import generate_user_data
from api_client import APIClient


@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user(api_client, user_data):

    response = api_client.create_user(user_data)

    assert response.status_code == 200

    token = response.json()["accessToken"]

    yield user_data, token

    api_client.delete_user(token)

@pytest.fixture
def get_ingredients(api_client):
    response = api_client.get_ingredients_data()

    assert response.status_code == 200

    ingredients_list = response.json()["data"]

    ingredients_ids = []

    for ingredient in ingredients_list[:3]:
        ingredients_ids.append(ingredient["_id"])

    assert len(ingredients_ids) == 3

    return ingredients_ids

@pytest.fixture
def cleanup_user(api_client):
    tokens = []

    yield tokens

    for token in tokens:
        if token:
            api_client.delete_user(token)
