from playwright.sync_api import Page, expect
import logging

logger = logging.getLogger(__name__)

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url):
        logger.info(f"Navigating to {url}")
        self.page.goto(url)

    def wait_for_element(self, locator, timeout=30000):
        return self.page.wait_for_selector(locator, timeout=timeout)

    def click_element(self, locator):
        logger.info(f"Clicking on {locator}")
        self.page.click(locator)

    def fill_text(self, locator, text):
        logger.info(f"Filling {text} in {locator}")
        self.page.fill(locator, text)

    def get_text(self, locator):
        return self.page.text_content(locator)

    def is_element_visible(self, locator):
        return self.page.is_visible(locator)

    def expect_element_visible(self, locator):
        expect(self.page.locator(locator)).to_be_visible()

    def expect_text(self, locator, text):
        expect(self.page.locator(locator)).to_have_text(text)