import pytest
from src.pages.login_page import LoginPage
from src.pages.product_page import ProductPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.utils.base_test import BaseTest

class TestCheckout(BaseTest):

    def login_add_checkout(self, page):
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("standard_user")
        login_page.login(creds["username"], creds["password"])
        product_page = ProductPage(page)
        product_page.add_item_to_cart(0)
        product_page.go_to_cart()
        cart_page = CartPage(page)
        cart_page.proceed_to_checkout()
        return CheckoutPage(page)

    def test_valid_checkout(self, page):  # TC021
        checkout_page = self.login_add_checkout(page)
        data = self.config.get_checkout_data()
        checkout_page.fill_checkout_form(data["first_name"], data["last_name"], data["zip_code"])
        checkout_page.click_continue()
        checkout_page.click_finish()
        assert checkout_page.get_confirmation_message() == "Thank you for your order!"

    @pytest.mark.parametrize("first,last,zip,expected_error", [
        ("", "Doe", "12345", "First Name is required"),  # TC022
        ("John", "", "12345", "Last Name is required"),  # TC023
        ("John", "Doe", "", "Postal Code is required"),  # TC024
    ])
    def test_checkout_validation(self, page, first, last, zip, expected_error):
        checkout_page = self.login_add_checkout(page)
        checkout_page.fill_checkout_form(first, last, zip)
        checkout_page.click_continue()
        # Assuming error message locator
        error = page.text_content(".error-message-container")
        assert expected_error in error

    def test_cancel_checkout(self, page):  # TC026
        checkout_page = self.login_add_checkout(page)
        data = self.config.get_checkout_data()
        checkout_page.fill_checkout_form(data["first_name"], data["last_name"], data["zip_code"])
        checkout_page.click_cancel()
        assert "/cart.html" in page.url