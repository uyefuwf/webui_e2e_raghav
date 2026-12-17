from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.username = self.get_by_role(
            "textbox", name="Username"
        )

        self.password = self.get_by_role(
            "textbox", name="Password"
        )

        self.sign_in = self.get_by_role(
            "button", name="Sign In"
        )

    def login(self, username, password):
        self.fill(self.username, username)
        self.fill(self.password, password)
        self.click(self.sign_in)