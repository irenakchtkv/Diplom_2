import requests
import allure
from urls import URL

class APIClient:

    @allure.step("Отправка запроса на создание пользователя")
    def create_user(self, payload):
        return requests.post(f"{URL.MAIN_URL}{URL.CREATE_USER}", json=payload)

    @allure.step("Отправка запроса на авторизацию пользователя")
    def login_user(self, payload):
        return requests.post(f"{URL.MAIN_URL}{URL.LOGIN_USER}", json=payload)

    @allure.step("Отправка запроса на получение данных об ингредиентах")
    def get_ingredients_data(self):
        return requests.get(f"{URL.MAIN_URL}{URL.GET_INGREDIENTS}")

    @allure.step("Отправка запроса на создание заказа с токеном")
    def create_order_with_token(self, payload, token):
        return requests.post(f"{URL.MAIN_URL}{URL.CREATE_ORDER}", json=payload, headers={"Authorization": token})

    @allure.step("Отправка запроса на создание заказа без токена")
    def create_order_without_token(self, payload):
        return requests.post(f"{URL.MAIN_URL}{URL.CREATE_ORDER}", json=payload)

    @allure.step("Отправка запроса на удаление пользователя")
    def delete_user(self, token):
        return requests.delete(f"{URL.MAIN_URL}{URL.DELETE_USER}", headers={"Authorization": token})

    