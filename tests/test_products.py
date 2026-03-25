import pytest
from src.pages.login_page import LoginPage
from src.pages.product_page import ProductPage
from src.utils.base_test import BaseTest

class TestProducts(BaseTest):

    def login_standard(self, page):
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("standard_user")
        login_page.login(creds["username"], creds["password"])

    @pytest.mark.parametrize("sort_option,expected_order", [
        ("az", "ascending"),  # TC008
        ("za", "descending"),  # TC009
        ("lohi", "price_asc"),  # TC010
        ("hilo", "price_desc"),  # TC011
    ])
    def test_sort_products(self, page, sort_option, expected_order):
        self.login_standard(page)
        product_page = ProductPage(page)
        product_page.sort_products(sort_option)
        names = product_page.get_product_names()
        prices = product_page.get_product_prices()
        if expected_order == "ascending":
            assert names == sorted(names)
        elif expected_order == "descending":
            assert names == sorted(names, reverse=True)
        elif expected_order == "price_asc":
            assert prices == sorted(prices)
        elif expected_order == "price_desc":
            assert prices == sorted(prices, reverse=True)

    def test_add_single_item(self, page):  # TC012
        self.login_standard(page)
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        assert product_page.get_cart_badge_count() == "1"

    def test_add_multiple_items(self, page):  # TC013
        self.login_standard(page)
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        product_page.add_item_to_cart(1)
        assert product_page.get_cart_badge_count() == "2"

    def test_remove_item_from_products(self, page):  # TC014
        self.login_standard(page)
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        assert product_page.get_cart_badge_count() == "1"
        product_page.remove_item_from_cart(0)
        assert product_page.get_cart_badge_count() == "0"

    def test_view_product_details(self, page):  # TC015
        self.login_standard(page)
        product_page = ProductPage(page)
        # Click on first item name
        page.click(".inventory_item_name")
        assert "/inventory-item.html" in page.url

    def test_back_to_products(self, page):  # TC016
        self.login_standard(page)
        page.click(".inventory_item_name")
        page.click("#back-to-products")
        assert "/inventory.html" in page.url