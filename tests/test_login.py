import pytest
from src.pages.login_page import LoginPage
from src.utils.base_test import BaseTest

class TestLogin(BaseTest):

    @pytest.mark.parametrize("username,password,expected_error", [
        ("standard_user", "secret_sauce", None),  # TC001
        ("invalid_user", "secret_sauce", "Username and password do not match"),  # TC002
        ("standard_user", "wrong_pass", "Username and password do not match"),  # TC003
        ("", "secret_sauce", "Username is required"),  # TC004
        ("standard_user", "", "Password is required"),  # TC005
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),  # TC006
    ])
    def test_login_scenarios(self, page, username, password, expected_error):
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        login_page.login(username, password)
        if expected_error:
            assert login_page.is_error_visible()
            assert expected_error in login_page.get_error_message()
        else:
            # Check redirected to products
            assert "/inventory.html" in page.url

    def test_problem_user_login(self, page):  # TC_EXTRA1: Test with problem_user
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("problem_user")
        login_page.login(creds["username"], creds["password"])
        assert "/inventory.html" in page.url

    def test_performance_glitch_user_login(self, page):  # TC_EXTRA2: Test with performance_glitch_user
        login_page = LoginPage(page)
        login_page.navigate_to("/")
        creds = self.config.get_credentials("performance_glitch_user")
        login_page.login(creds["username"], creds["password"])
        assert "/inventory.html" in page.url