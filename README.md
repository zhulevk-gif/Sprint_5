# Sprint_5

UI-автотесты для учебного сервиса «Доска».


## Описание проекта

В проекте написаны UI-тесты на Python с использованием Selenium и Pytest.

Проверяются сценарии:
- регистрация пользователя;
- login пользователя;
- logout пользователя;
- создание объявления.


## Структура проекта

- `tests/test_registration.py` — тесты регистрации;
- `tests/test_auth.py` — тесты login и logout;
- `tests/test_ads.py` — тесты создания объявления;
- `conftest.py` — фикстуры;
- `locators.py` — локаторы.

## Запуск тестов

```bash
python -m pytest
```