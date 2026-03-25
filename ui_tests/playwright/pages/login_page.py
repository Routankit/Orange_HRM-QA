class LoginPage:
    """
    Playwright version of LoginPage POM.
    Notice: no explicit waits needed — Playwright auto-waits for elements.
    """

    def __init__(self, page):
        self.page = page
        # Locators as strings — Playwright uses CSS and text selectors
        self.username_input  = "input[name='username']"
        self.password_input  = "input[name='password']"
        self.login_button    = "button[type='submit']"
        self.error_message   = "p.oxd-alert-content-text"
        self.dashboard_header = "h6:text('Dashboard')"
        self.required_msg    = "span:text('Required')"

    def enter_username(self, username):
        self.page.fill(self.username_input, username)
        # page.fill() clears the field and types — no .clear() needed

    def enter_password(self, password):
        self.page.fill(self.password_input, password)

    def click_login(self):
        self.page.click(self.login_button)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        return self.page.inner_text(self.error_message)

    def is_dashboard_visible(self):
        try:
            self.page.wait_for_selector(self.dashboard_header, timeout=10000)
            return True
        except:
            return False

    def is_required_message_visible(self):
        try:
            self.page.wait_for_selector(self.required_msg, timeout=5000)
            return True
        except:
            return False