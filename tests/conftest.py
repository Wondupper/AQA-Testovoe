import pytest
from playwright.sync_api import sync_playwright

from pages.swag_labs_page import SwagLabsLoginPage

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

@pytest.fixture
def login_page(page):
    return SwagLabsLoginPage(page)