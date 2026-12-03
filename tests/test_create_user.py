import pytest
import allure
import data

class TestCreateUser:


    @allure.title("Создание уникального пользователя")
    def test_create_user_success(self, api_client, user_data, cleanup_user):
        payload = user_data

        response = api_client.create_user(payload)
        response_body = response.json()

        token = response_body.get("accessToken")
        cleanup_user.append(token)


        assert response.status_code == 200
        assert type(response.json()) is dict
        assert response_body["success"] is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert response_body["accessToken"]
        assert response_body["refreshToken"]

    @allure.title("Повторная регистрация существующего пользователя")
    def test_create_existing_user(self, api_client, registered_user):
        user_data, _ = registered_user

        payload = user_data

        second_response = api_client.create_user(payload)
        response_body = second_response.json()

        assert second_response.status_code == 403
        assert type(response_body) is dict
        assert response_body["success"] is False
        assert response_body["message"] == data.MSSG_ALREADY_EXISTS

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.title("Регистрация пользователя без поля: {missing_field}")
    def test_create_user_without_required_field(self, missing_field, api_client, user_data, cleanup_user):
        payload = user_data.copy()

        del payload[missing_field]

        response = api_client.create_user(payload)
        response_body = response.json()

        token = response_body.get("accessToken")
        cleanup_user.append(token)

        assert response.status_code == 403
        assert type(response_body) is dict
        assert response_body["success"] is False
        assert response_body["message"] == data.MSSG_EMPTY_FIELD

