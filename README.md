### Локальный запуск
1) Клонировать репозиторий
2) (Опционально) Создать виртуальное окружение для проекта: 
    * `python -m venv venv`, затем `source venv/bin/activate` на Linux
    * `python -m venv venv`, затем `venv\Scripts\activate` на Linux
3) Установить зависимости: `pip install -r requirements.txt`
4) Установить драйвера для playwrigth: `playwright install`
5) Запустить тесты: `pytest`. Результаты тестов будут в консоли.
6) (Опционально) При наличии allure на пк можно посмотреть красивый отчет: `allure serve allure-results`

### Docker
1) Клонировать репозиторий
2) В корне проекта выполнить команду: `docker build -t pytest-autotests .`
3) Запуск контейнера с тестами: `docker run pytest-autotests`