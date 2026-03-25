import pytest
from ui_tests.playwright.pages.login_page import LoginPage

class TestLogin:

    def test_valid_login(self, playwright_page):
        """TC_LOGIN_001 — Valid login with correct credentials"""
        page = LoginPage(playwright_page)
        page.login("Admin", "admin123")
        assert page.is_dashboard_visible(), "Dashboard not visible after valid login"

    def test_invalid_password(self, playwright_page):
        """TC_LOGIN_002 — Invalid login with wrong password"""
        page = LoginPage(playwright_page)
        page.login("Admin", "wrongpass")
        error = page.get_error_message()
        assert "Invalid credentials" in error, f"Expected error message, got: {error}"

    def test_invalid_username(self, playwright_page):
        """TC_LOGIN_003 — Invalid login with wrong username"""
        page = LoginPage(playwright_page)
        page.login("wronguser", "admin123")
        error = page.get_error_message()
        assert "Invalid credentials" in error

    def test_empty_username(self, playwright_page):
        """TC_LOGIN_004 — Empty username field"""
        page = LoginPage(playwright_page)
        page.enter_password("admin123")
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"

    def test_empty_password(self, playwright_page):
        """TC_LOGIN_005 — Empty password field"""
        page = LoginPage(playwright_page)
        page.enter_username("Admin")
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"

    def test_both_fields_empty(self, playwright_page):
        """TC_LOGIN_006 — Both fields empty"""
        page = LoginPage(playwright_page)
        page.click_login()
        assert page.is_required_message_visible(), "Required message not shown"