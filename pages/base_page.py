from playwright.sync_api import Page

class BasePage:
    base_url = "http://testshop.qa-practice.com/"
    page_url = None

    def __init__(self, driver: Page, timeout: int = 15):
        self.driver = driver
        self.timeout_ms = timeout * 1000

    def open_page(self):
        if self.page_url is None:
            raise NotImplementedError("Page can not be opened for this page class")
        self.driver.goto(f"{self.base_url}{self.page_url}", wait_until="domcontentloaded")

    def _locator(self, locator: str):
        return self.driver.locator(locator)

    def find(self, locator: str):
        element = self._locator(locator).first
        element.wait_for(state="attached", timeout=self.timeout_ms)
        return element

    def find_all(self, locator: str):
        self._locator(locator).first.wait_for(state="attached", timeout=self.timeout_ms)
        return self._locator(locator)

    def count(self, locator: str) -> int:
        self._locator(locator).first.wait_for(state="attached", timeout=self.timeout_ms)
        return self._locator(locator).count()

    def click_element(self, locator: str):
        self._locator(locator).first.click(timeout=self.timeout_ms)

    def enter_text(self, locator: str, text: str):
        field = self._locator(locator).first
        field.wait_for(state="visible", timeout=self.timeout_ms)
        field.fill(text)

    def get_text(self, locator: str):
        return (self.find(locator).text_content() or "").strip()

    def is_displayed(self, locator: str):
        return self._locator(locator).first.is_visible()

    def get_current_url(self):
        return self.driver.url

    def wait_for_url_contains(self, text: str):
        self.driver.wait_for_function(
            "(value) => window.location.href.includes(value)",
            arg=text,
            timeout=self.timeout_ms,
        )
