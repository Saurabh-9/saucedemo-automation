import pytest
import logging
from src.utils.config_reader import ConfigReader

logger = logging.getLogger(__name__)

class BaseTest:
    config = ConfigReader()

    @pytest.fixture(autouse=True)
    def setup_teardown(self, page):
        self.page = page
        logger.info("Test setup")
        yield
        logger.info("Test teardown")
        # Add screenshot on failure
        if hasattr(pytest, '_current_test') and pytest._current_test.failed:
            self.page.screenshot(path=f"reports/screenshot_{pytest._current_test.name}.png")