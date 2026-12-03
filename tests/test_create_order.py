import pytest
import allure
import data

class TestCreateOrder:


    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, api_client, registered_user, get_ingredients):
        _, token = registered_user

        payload = {"ingredients": get_ingredients}

        response = api_client.create_order_with_token(payload, token)

        response_body = response.json()

        assert response.status_code == 200
        assert type(response_body) is dict
        assert response_body["success"] is True
        assert response_body["name"]
        assert type(response_body["name"]) is str
        assert type(response_body["order"]["number"]) is int
        assert response_body["order"]["number"] > 0


    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self, api_client, get_ingredients):
        
        payload = {"ingredients": get_ingredients}
        
        response = api_client.create_order_without_token(payload)

        response_body = response.json()

        assert response.status_code == 200
        assert type(response_body) is dict
        assert response_body["success"] is True
        assert response_body["name"]
        assert type(response_body["name"]) is str
        assert type(response_body["order"]["number"]) is int
        assert response_body["order"]["number"] > 0


    @pytest.mark.parametrize("ingredients_amount", [1, 2, 3])
    @allure.title("Создание заказа с количеством ингредиентов: {ingredients_amount}")
    def test_create_order_varying_ingredients_amount(self, ingredients_amount, api_client, registered_user, get_ingredients):
        _, token = registered_user
         
        payload = {"ingredients": get_ingredients[:ingredients_amount]}
         
        response = api_client.create_order_with_token(payload, token)
    
        response_body = response.json()
    
        assert response.status_code == 200
        assert type(response_body) is dict
        assert response_body["success"] is True
        assert response_body["name"]
        assert type(response_body["name"]) is str
        assert type(response_body["order"]["number"]) is int
        assert response_body["order"]["number"] > 0


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, api_client, registered_user):
        _, token = registered_user

        payload = data.EMPTY_INGREDIENT_LIST

        response = api_client.create_order_with_token(payload, token)

        response_body = response.json()

        assert response.status_code == 400
        assert type(response_body) is dict
        assert response_body["success"] is False
        assert response_body["message"] == data.MSSG_NO_INGREDIENTS

    @allure.title("Создание заказа с неверным хэшем ингредиента")
    def test_create_order_with_incorrect_ingredient_hash(self, api_client, registered_user):
        _, token = registered_user
    
        payload = {"ingredients": [data.INVALID_INGREDIENT_ID]}
    
        response = api_client.create_order_with_token(payload, token)
    
        assert response.status_code == 500