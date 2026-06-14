# Автоматизированные тесты REST API JSONPlaceholder

## Описание проекта

Проект содержит набор тестов для проверки базовых CRUD-операций (GET, POST, PUT, DELETE) над ресурсом `/posts` публичного API [JSONPlaceholder](https://jsonplaceholder.typicode.com/).  
Тесты написаны на Python с использованием библиотек `pytest` и `requests`.

**Основные возможности:**
- Проверка статус-кодов ответов.
- Валидация структуры и содержимого JSON.
- Параметризация тестов для POST и PUT.
- Негативный тест (запрос несуществующего поста).
- Идемпотентность: тесты не зависят от порядка выполнения и не мешают друг другу.
- Использование фикстур для управления HTTP-сессией и тестовыми данными.

## Структура проекта
```
jsonplaceholder_tests/
│
├── tests/
│ ├── init.py        # Пакетный модуль
│ ├── test_posts.py  # Основные тесты для /posts
│ └── conftest.py    # Фикстуры и общие настройки pytest
│
├── requirements.txt # Зависимости проекта
├── README.md        # Данный файл
└── .gitignore       # Игнорируемые файлы и папки
```

## Установка и запуск

### 1. Клонирование или создание проекта

Скопируйте файлы в соответствии с указанной структурой.

### 2. Установка зависимостей

Рекомендуется использовать виртуальное окружение:

```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
```

Установка зависимостей:
```bash
pip install -r requirements.txt
```

### 3. Запуск тестов

Из корневой директории проекта выполните:
```bash
pytest tests/ -v
```

Для более подробного вывода (включая print-ы):
```bash
pytest tests/ -v -s
```

Чтобы запустить только определённый тест:
``` bash
pytest tests/test_posts.py::TestPosts::test_get_single_post_status_and_keys -v
```

### Ожидаемый вывод

При успешном прохождении всех тестов вы увидите примерно следующее:
``` text
=================================================================================================== test session starts ===================================================================================================
platform linux -- Python 3.x.x, pytest-8.3.3, pluggy-1.x.x platform linux -- Python 3.12.3, pytest-8.3.3, pluggy-1.6.0 -- /home/user/.../jsonplaceholder_tests/venv/bin/python3
cachedir: .pytest_cache
rootdir: /.../jsonplaceholder_tests
collected 9 items

tests/test_posts.py::TestPosts::test_get_single_post_status_and_keys[1-200] PASSED                                                                                                                                  [ 11%]
tests/test_posts.py::TestPosts::test_get_single_post_status_and_keys[100-200] PASSED                                                                                                                                [ 22%]
tests/test_posts.py::TestPosts::test_get_all_posts PASSED                                                                                                                                                           [ 33%]
tests/test_posts.py::TestPosts::test_create_post[post_data0] PASSED                                                                                                                                                 [ 44%]
tests/test_posts.py::TestPosts::test_create_post[post_data1] PASSED                                                                                                                                                 [ 55%]
tests/test_posts.py::TestPosts::test_update_post[update_data0] PASSED                                                                                                                                               [ 66%]
tests/test_posts.py::TestPosts::test_update_post[update_data1] PASSED                                                                                                                                               [ 77%]
tests/test_posts.py::TestPosts::test_delete_post PASSED                                                                                                                                                             [ 88%]
tests/test_posts.py::TestPosts::test_get_nonexistent_post PASSED                                                                                                                                                    [100%]
=================================================================================================== 9 passed in 11.73s ====================================================================================================
```
### Примечания

    API JSONPlaceholder является фейковым и не сохраняет данные между запросами (все изменения симулируются). Поэтому тесты на создание/обновление/удаление всегда успешны, даже если ресурс не существует.
    Для обеспечения идемпотентности тесты используют только существующие ресурсы (например, id=1) или генерируют уникальные данные (фикстура unique_post_data – в данном проекте не используется, но может быть добавлена при необходимости).
    Негативный тест проверяет корректный код 404 для несуществующего поста.
