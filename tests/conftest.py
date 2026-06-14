import pytest
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def api_session():
    """
    Фикстура, создающая сессию requests.Session на всю сессию тестов,
    заложены 3 попытки на случай проблем на сервере или с сетью.
    """
    session = requests.Session()
    retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[500, 502, 503, 504])
    session.mount('https://', HTTPAdapter(max_retries=retries))
    session.headers.update({"Content-Type": "application/json"})

    # Добавил таймаут 10 секунд для всех запросов через обёртку (были зависания) на тесте test_update_post
    original_request = session.request
    def request_with_timeout(method, url, **kwargs):
        kwargs.setdefault('timeout', 10)
        return original_request(method, url, **kwargs)
    session.request = request_with_timeout
    yield session
    session.close()

@pytest.fixture(scope="session")
def base_url():
    """Возвращает базовый URL API."""
    return BASE_URL

@pytest.fixture(scope="function")
def unique_post_data():
    """
    Фикстура генерирует уникальные данные для создания поста,
    чтобы тесты не влияли друг на друга.
    """
    import time
    timestamp = int(time.time())
    return {
        "title": f"Test Post {timestamp}",
        "body": f"Body content {timestamp}",
        "userId": 1
    }