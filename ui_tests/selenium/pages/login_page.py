from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """
        Page Object Model for the OrangeHRM Login page.
        All locators and actions related to login live here.
        The test file never touches find_element directly.
        """

    # ── Locators -----------------------------------------
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class, 'oxd-text oxd-text--p oxd-alert-content-text')]")
    REQUIRED_MSG = (By.XPATH, "//span[text()='Required']")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        # WebDriverWait(driver, 10) means:
        # "wait up to 10 seconds for an element before failing"
        # This replaces time.sleep() — much better practice

        # ── Actions ───────────────────────────────────────────────────────────────
    def enter_username(self, username):
        field = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        field.clear()
        field.send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def login(self, username, password):
        # Combines the 3 steps above into one convenient method
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

        # ── Getters (for assertions in tests) ────────────────────────────────────

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text

    def is_dashboard_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DASHBOARD_HEADER))
            return True
        except:
            return False

    def is_required_message_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.REQUIRED_MSG))
            return True
        except:
            return False
