# SQLModel PostgreSQL Workshop

Учебный проект на FastAPI с использованием PostgreSQL, SQLModel и Alembic.

## Описание проекта

Проект реализует REST API для работы с пользователями и их объектами (Items).

В проекте реализованы:

- создание пользователей;
- создание items;
- получение item по ID;
- получение всех items пользователя;
- удаление item;
- работа с PostgreSQL;
- миграции Alembic;
- Swagger-документация.

---

# Используемые технологии

- Python 3.12
- FastAPI
- PostgreSQL
- SQLModel
- SQLAlchemy
- Alembic
- Uvicorn
- Psycopg2

---

# Структура проекта

```text
project/
│
├── alembic/
├── models/
├── repositories/
├── routes/
├── main.py
├── database.py
├── requirements.txt
├── alembic.ini
└── README.md
Установка проекта
1. Клонирование репозитория
git clone https://github.com/USERNAME/REPOSITORY.git
2. Переход в папку проекта
cd sqlmodel_postgresql_workshop
3. Установка зависимостей
pip install -r requirements.txt
Настройка PostgreSQL

Необходимо установить PostgreSQL и создать базу данных.

Пример параметров подключения:

DATABASE_URL = "postgresql://username:password@localhost/dbname"
Применение миграций
python -m alembic upgrade head
Запуск проекта
python -m uvicorn main:app --reload

После запуска сервер будет доступен по адресу:

http://127.0.0.1:8000
Swagger документация

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc
Реализованные эндпоинты
Users
Создание пользователя
POST /users/
Items
Создание item
POST /items/
Получение item по ID
GET /items/{item_id}
Получение items пользователя
GET /items/user/{user_id}
Удаление item
DELETE /items/{item_id}
Пример создания пользователя
{
  "username": "dima",
  "email": "dima@example.com"
}
Пример создания item
{
  "title": "Laptop",
  "description": "Work laptop",
  "user_id": 1
}
Тестирование API

Все эндпоинты тестировались через Swagger UI.
