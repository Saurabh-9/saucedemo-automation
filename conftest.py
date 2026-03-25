import pytest
import logging
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from playwright.sync_api import Browser, BrowserContext, Page
from src.utils.config_reader import ConfigReader

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

config = ConfigReader()

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "base_url": config.get_base_url(),
    }

@pytest.fixture
def page(browser: Browser, page: Page) -> Page:
    # Can add setup here
    yield page
    # Teardown if needed