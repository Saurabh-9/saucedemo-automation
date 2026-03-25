import pytest
from src.pages.login_page import LoginPage
from src.pages.product_page import ProductPage
from src.utils.base_test import BaseTest

class TestEdge(BaseTest):

    def test_direct_cart_access(self, page):  # TC027
        page.goto("/cart.html")
        # Should redirect to login
        assert "/cart.html" not in page.url or page.url.endswith("/")

    def test_direct_checkout_access(self, page):  # TC028
        page.goto("/checkout-step-one.html")
        # Should redirect
        assert "/checkout-step-one.html" not in page.url

    def test_logout_cart_persistence(self, page):  # TC029
        # Login, add item
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("standard_user")
        login_page.login(creds["username"], creds["password"])
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        assert product_page.get_cart_badge_count() == "1"
        # Logout
        page.click("#react-burger-menu-btn")
        page.click("#logout_sidebar_link")
        # Login again
        login_page.navigate_to("/")
        login_page.login(creds["username"], creds["password"])
        # Cart persists after logout (actual behavior)
        assert product_page.get_cart_badge_count() == "1"

    def test_add_all_items(self, page):  # TC030
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("standard_user")
        login_page.login(creds["username"], creds["password"])
        product_page = ProductPage(page)
        items = page.query_selector_all(".btn_inventory")
        for item in items:
            item.click()
        assert product_page.get_cart_badge_count() == str(len(items))