import pytest
import allure
import data


class TestLoginUser:


    @allure.title("Авторизация существующего пользователя")
    def test_login_user_success(self, api_client, registered_user):
        user_data, _ = registered_user

        auth_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }

        response = api_client.login_user(auth_data)

        response_body = response.json()

        assert response.status_code == 200
        assert type(response_body) is dict
        assert response_body["success"] is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert response_body["accessToken"]
        assert response_body["refreshToken"]


    @pytest.mark.parametrize("incorrect_data", [
        {"email": data.INCORRECT_USER_DATA["email"]},
        {"password": data.INCORRECT_USER_DATA["password"]},
        data.INCORRECT_USER_DATA
    ])
    @allure.title("Авторизация пользователя с некорректными учётными данными")
    def test_login_user_with_incorrect_credential(self, incorrect_data, api_client, registered_user):
        user_data, _ = registered_user

        auth_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }

        auth_data.update(incorrect_data)

        response = api_client.login_user(auth_data)

        response_body = response.json()

        assert response.status_code == 401
        assert response_body["success"] is False
        assert response_body["message"] == data.MSSG_INCORRECT_DATA
