
from playwright.sync_api import Page, Locator, expect


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    # Locator creation
    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def get_by_role(self, role, name=None):
        return self.page.get_by_role(role, name=name)

    def get_by_text(self, text):
        return self.page.get_by_text(text)

    def get_by_placeholder(self, text):
        return self.page.get_by_placeholder(text)

    # Common interactions
    def click(self, locator: Locator):
        locator.click()

    def fill(self, locator: Locator, value: str):
        locator.fill(value)

    def clear(self, locator: Locator):
        locator.clear()

    def press(self, locator: Locator, key: str):
        locator.press(key)

    def hover(self, locator: Locator):
        locator.hover()

    def select_option(self, locator: Locator, value):
        locator.select_option(value)

    # Element information
    def get_text(self, locator: Locator):
        return locator.inner_text()

    def get_attribute(self, locator: Locator, name: str):
        return locator.get_attribute(name)

    def is_visible(self, locator: Locator):
        return locator.is_visible()

    # Assertions
    def verify_visible(self, locator: Locator):
        expect(locator).to_be_visible()

    def verify_text(self, locator: Locator, expected: str):
        expect(locator).to_have_text(expected)

    # Navigation
    def navigate(self, url: str):
        self.page.goto(url)
    