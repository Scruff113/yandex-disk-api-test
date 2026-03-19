Yandex Disk API Autotests

Тестовое задание: автотесты для API Яндекс.Диска.

Стек
	* Python
    * pytest
    * requests

Как запустить
	1.	Установить зависимости:
pip install -r requirements.txt
	2.	Создать файл .env и добавить токен:
YANDEX_TOKEN=Токен - получить "https://yandex.ru/dev/disk/poligon/"
	3.	Запустить тесты:
pytest -v

Что проверяется
	* получение информации о диске
	* создание папки  
    * получение информации о папке
	* копирование папки
	* удаление папки

Структура

tests1.py — тесты
conftest.py — настройки