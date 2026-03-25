import pytest
from ui_tests.selenium.pages.login_page import LoginPage

class TestLogin:

    def test_valid_login(self, selenium_driver):
        """TC_LOGIN_001 — Valid login with correct credentials"""
        page = LoginPage(selenium_driver)
        page.login("Admin", "admin123")
        assert page.is_dashboard_visible(), "Dashboard not visible after valid login"

    def test_invalid_password(self, selenium_driver):
        """TC_LOGIN_002 — Invalid login with wrong password"""
        page = LoginPage(selenium_driver)
        page.login("Admin", "wrongpass")
        error = page.get_error_message()
        assert "Invalid credentials" in error, f"Expected error message, got: {error}"

    def test_invalid_username(self, selenium_driver):
        """TC_LOGIN_003 — Invalid login with wrong username"""
        page = LoginPage(selenium_driver)
        page.login("wronguser", "admin123")
        error = page.get_error_message()
        assert "Invalid credentials" in error, f"Expected error message, got: {error}"

    def test_empty_username(self, selenium_driver):
        """TC_LOGIN_004 — Empty username field"""
        page = LoginPage(selenium_driver)
        page.enter_password("admin123")
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"

    def test_empty_password(self, selenium_driver):
        """TC_LOGIN_005 — Empty password field"""
        page = LoginPage(selenium_driver)
        page.enter_username("Admin")
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"

    def test_both_fields_empty(self, selenium_driver):
        """TC_LOGIN_006 — Both fields empty"""
        page = LoginPage(selenium_driver)
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"