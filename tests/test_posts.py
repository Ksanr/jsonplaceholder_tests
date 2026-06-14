import pytest
import requests

class TestPosts:
    """Класс, группирующий тесты для постов."""

    # --------------------------------------------------------------------------
    # GET requests
    # --------------------------------------------------------------------------

    @pytest.mark.parametrize("post_id, expected_status", [
        (1, 200),      # существующий пост
        (100, 200),    # существующий пост
    ])
    def test_get_single_post_status_and_keys(self, api_session, base_url, post_id, expected_status):
        """
        Тест GET /posts/{id}:
        - проверяет статус-код
        - проверяет наличие обязательных ключей в JSON
        """
        url = f"{base_url}/posts/{post_id}"
        response = api_session.get(url)

        assert response.status_code == expected_status, \
            f"Ожидаем {expected_status}, получили {response.status_code}"

        data = response.json()
        # Проверка структуры: ожидаемые ключи
        expected_keys = {"id", "title", "body", "userId"}
        assert expected_keys.issubset(data.keys()), \
            f"В ответе пропущены ключи: {expected_keys - set(data.keys())}"

        # Дополнительно проверяем, что id в ответе совпадает с запрошенным
        assert data["id"] == post_id, f"Expected id {post_id}, got {data['id']}"

    def test_get_all_posts(self, api_session, base_url):
        """Тест GET /posts - получение списка всех постов."""
        url = f"{base_url}/posts"
        response = api_session.get(url)

        assert response.status_code == 200
        data = response.json()

        # Проверяем, что ответ является списком и содержит хотя бы один пост
        assert isinstance(data, list), "Ответ не является списком"
        assert len(data) > 0, "Список сообщений пуст"

        # Проверяем структуру первого поста
        first_post = data[0]
        expected_keys = {"id", "title", "body", "userId"}
        assert expected_keys.issubset(first_post.keys()), \
            f"В первом посте пропущены ключи: {expected_keys - set(first_post.keys())}"

    # --------------------------------------------------------------------------
    # POST request
    # --------------------------------------------------------------------------

    @pytest.mark.parametrize("post_data", [
        {"title": "foo", "body": "bar", "userId": 1},
        {"title": "baz", "body": "qux", "userId": 2},
    ])
    def test_create_post(self, api_session, base_url, post_data):
        """
        Тест POST /posts - создание нового поста.
        """
        url = f"{base_url}/posts"
        response = api_session.post(url, json=post_data)

        # JSONPlaceholder возвращает 201 Created для POST
        assert response.status_code == 201, \
            f"Ожидаем 201, получили {response.status_code}"

        created_post = response.json()
        # Проверяем, что сервер вернул переданные поля
        assert created_post["title"] == post_data["title"]
        assert created_post["body"] == post_data["body"]
        assert created_post["userId"] == post_data["userId"]
        # У созданного поста должен быть id (обычно 101 для JSONPlaceholder)
        assert "id" in created_post, "В ответе не поля 'id'"

    # --------------------------------------------------------------------------
    # PUT request (полное обновление)
    # --------------------------------------------------------------------------

    @pytest.mark.parametrize("update_data", [
        {"title": "updated title", "body": "updated body", "userId": 1},
        {"title": "new title", "body": "new body", "userId": 2},
    ])
    def test_update_post(self, api_session, base_url, update_data):
        """
        Тест PUT /posts/{id} - полное обновление существующего поста.
        Используется существующий пост с id=1.
        """
        post_id = 1
        url = f"{base_url}/posts/{post_id}"
        response = api_session.put(url, json=update_data)

        assert response.status_code == 200, \
            f"Ожидаем 200, получили {response.status_code}"

        updated_post = response.json()
        # Проверяем, что все поля обновлены
        assert updated_post["title"] == update_data["title"]
        assert updated_post["body"] == update_data["body"]
        assert updated_post["userId"] == update_data["userId"]
        assert updated_post["id"] == post_id

    # --------------------------------------------------------------------------
    # DELETE request
    # --------------------------------------------------------------------------

    def test_delete_post(self, api_session, base_url):
        """
        Тест DELETE /posts/{id} - удаление поста.
        Проверяем, что код ответа 200.
        """
        post_id = 1
        url = f"{base_url}/posts/{post_id}"
        response = api_session.delete(url)

        assert response.status_code == 200, \
            f"Ожидаем 200, получили {response.status_code}"

        # Примечание: API не возвращает тело ответа при DELETE, поэтому только статус.

    # --------------------------------------------------------------------------
    # Negative test
    # --------------------------------------------------------------------------

    def test_get_nonexistent_post(self, api_session, base_url):
        """
        Негативный тест: запрос GET к несуществующему посту.
        Проверяем, что код ответа 404.
        """
        nonexistent_id = 999999
        url = f"{base_url}/posts/{nonexistent_id}"
        response = api_session.get(url)

        assert response.status_code == 404, \
            f"Ожидаем 404, получили {response.status_code}"

        # Проверяем, что тело ответа пустое или содержит сообщение
        assert response.json() == {} or response.text == "", \
            "При запросе к несуществующему посту тело ответа должно быть пустым."