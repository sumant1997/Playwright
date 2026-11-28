from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_label("username")
        self.password = page.get_by_label("password")
        self.login_button = page.get_by_role("button", name="login")

    def navigate(self):
        self.page.goto("https://practicetestautomation.com/practice-test-login/")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
