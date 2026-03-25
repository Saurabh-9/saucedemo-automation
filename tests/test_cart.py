import pytest
from src.pages.login_page import LoginPage
from src.pages.product_page import ProductPage
from src.pages.cart_page import CartPage
from src.utils.base_test import BaseTest

class TestCart(BaseTest):

    def login_and_add_item(self, page):
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("standard_user")
        login_page.login(creds["username"], creds["password"])
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        product_page.go_to_cart()
        return CartPage(page)

    def test_go_to_cart(self, page):  # TC017
        cart_page = self.login_and_add_item(page)
        assert cart_page.get_cart_item_count() == 1

    def test_remove_item_from_cart(self, page):  # TC018
        cart_page = self.login_and_add_item(page)
        assert cart_page.get_cart_item_count() == 1
        cart_page.remove_item(0)
        assert cart_page.get_cart_item_count() == 0

    def test_continue_shopping(self, page):  # TC019
        cart_page = self.login_and_add_item(page)
        cart_page.continue_shopping()
        assert "/inventory.html" in page.url

    def test_proceed_to_checkout(self, page):  # TC020
        cart_page = self.login_and_add_item(page)
        cart_page.proceed_to_checkout()
        assert "/checkout-step-one.html" in page.url