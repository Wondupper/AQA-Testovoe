import allure

@allure.title("Успешный логин (standard_user / secret_sauce)")
def test_successful_login(login_page):

    with allure.step("Открытие страницы логина"):
        login_page.open()

    with allure.step("Выполнение логина с валидными данными"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Проверка, что логин выполнен успешно"):
        assert login_page.is_login_successful()


@allure.title("Логин с неверным паролем")
def test_login_with_invalid_password(login_page):

    with allure.step("Открытие страницы логина"):
        login_page.open()

    with allure.step("Ввод корректного логина и неверного пароля"):
        login_page.login("standard_user", "wrong_password")

    with allure.step("Проверка, что отображается сообщение об ошибке"):
        assert login_page.is_error_visible()

    with allure.step("Проверка, что пользователь остался на странице логина"):
        assert login_page.URL == login_page.page.url

    with allure.step("Проверка текста ошибки"):
        assert "Username and password do not match" in login_page.get_error_text()


@allure.title("Логин заблокированного пользователя (locked_out_user)")
def test_login_locked_out_user(login_page):

    with allure.step("Открытие страницы логина"):
        login_page.open()

    with allure.step("Попытка войти заблокированным пользователем"):
        login_page.login("locked_out_user", "secret_sauce")

    with allure.step("Проверка, что отображается сообщение об ошибке"):
        assert login_page.is_error_visible()

    with allure.step("Проверка, что пользователь остался на странице логина"):
        assert login_page.URL == login_page.page.url

    with allure.step("Проверка сообщения о блокировке пользователя"):
        assert "locked out" in login_page.get_error_text().lower()


@allure.title("Логин с пустыми полями")
def test_login_with_empty_fields(login_page):

    with allure.step("Открытие страницы логина"):
        login_page.open()

    with allure.step("Нажатие кнопки логина без ввода данных"):
        login_page.login("", "")

    with allure.step("Проверка, что отображается сообщение об ошибке"):
        assert login_page.is_error_visible()

    with allure.step("Проверка, что пользователь остался на странице логина"):
        assert login_page.URL == login_page.page.url

    with allure.step("Проверка текста ошибки"):
        assert "username is required" in login_page.get_error_text().lower()

@allure.title("Логин пользователем performance_glitch_user (проверить корректный переход и что "
              "страница открывается несмотря на возможные задержки)")
def test_login_performance_glitch_user(login_page):

    with allure.step("Открытие страницы логина"):
        login_page.open()

    with allure.step("Выполнение логина пользователем performance_glitch_user"):
        login_page.login("performance_glitch_user", "secret_sauce")

    with allure.step("Ожидание успешного логина несмотря на задержки"):
        assert login_page.wait_for_successful_login(timeout=15000)

