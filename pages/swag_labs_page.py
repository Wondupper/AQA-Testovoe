from playwright.sync_api import Page

class SwagLabsLoginPage:
    URL = "https://www.saucedemo.com/"
    INVENTORY_URL_PART = "inventory.html"

    def __init__(self, page: Page):
        self.page = page

        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def is_login_successful(self) -> bool:
        return self.INVENTORY_URL_PART in self.page.url

    def wait_for_successful_login(self, timeout: int = 10000) -> bool:
        try:
            self.page.wait_for_url(f"**/{self.INVENTORY_URL_PART}",timeout=timeout)
            return True
        except TimeoutError:
            return False

    def is_error_visible(self) -> bool:
        return self.error_message.is_visible()

    def get_error_text(self) -> str:
        return self.error_message.text_content()
