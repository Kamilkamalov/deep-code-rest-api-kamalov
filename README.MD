REST API сервис на FastAPI для сбора и анализа данных устройств.

Что умеет:
-принимать данные устройств
-хранить данные в SQLite
-создавать пользователей
-привязывать устройства к пользователям

Считает статистику:
-minimum
-maximum
-count
-sum
-median

Стек:
-FastAPI
-SQLAlchemy
-SQLite
-Docker
-Docker Compose
-Locust

Запуск:
docker-compose up --build

После запуска:

Swagger:
http://localhost:8001/docs

Locust:
http://localhost:8089

Примеры endpoint'ов:
Добавление пользователя:
POST /users

Добавление данных устройства:
POST /devices/{device_id}/data

Получение статистики устройства:
GET /devices/{device_id}/stats

Нагрузочное тестирование
Для нагрузочного тестирования использовался Locust.
Скриншоты результатов находятся в проекте.