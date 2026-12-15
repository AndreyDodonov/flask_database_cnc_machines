# py_cnc_catalog

Бойлерплейт-песочница на Flask + SQLite для каталога станков с ЧПУ.

## Что делает
- CRUD по станкам: список, добавление на отдельной странице, редактирование, удаление.
- Поиск по модели станка (`/?q=...`).
- Готовый каркас с тестами и CI в GitHub Actions, чтобы удобно допиливать под свои задачи.

## Стек
- Python 3.11, Flask, Jinja2
- SQLite (`sqlite3`)
- pytest, GitHub Actions

## Запуск и тесты

1. Создать и активировать окружение:
```bash
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate
```

2. Поставить зависимости
```bash
pip install -r requirements.txt
```

3. Запуск тестов
```bash
pytest -v
```

4. Запуск самого приложения
```bash
python app.py
```
По умолчанию открываетися на 5000м порту