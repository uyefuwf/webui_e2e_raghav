from pages.base_page import BasePage


class AccountsPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.current_password = self.locator("#currpassword")
        self.new_password = self.locator("#newpassword")
        self.confirm_new_password = self.locator("#cnfnewpassword")
        self.change_password_button = self.get_by_role(
            "button", name="Change Password"
        )
        self.password_length_message = self.get_by_text(
            "Password must be at least 12"
        )

        self.add_user_heading = self.get_by_role("heading", name="Add User")
        self.new_username = self.locator("#username")
        self.new_user_password = self.locator("#userpassword")
        self.user_role_option_one = self.locator("span").nth(3)
        self.user_role_option_two = self.locator("span").nth(4)
        self.add_button = self.get_by_role("button", name="Add")

        self.username_select = self.locator("#usernameSelect")
        self.delete_button = self.get_by_role("button", name="Delete")
        self.edit_button = self.get_by_role("button", name="Edit")
        self.edit_password = self.locator("#editPassword")
        self.edit_user_option = self.locator(
            ".input-field > div:nth-child(2) > .checkbox-btn > .checkbox-checkmark"
        )
        self.save_button = self.get_by_role("button", name="Save")

    def verify_short_password_rejected(self, current_password):
        self.fill(self.current_password, current_password)
        self.fill(self.new_password, "short")
        self.fill(self.confirm_new_password, "short")
        self.click(self.change_password_button)
        self.verify_visible(self.password_length_message)

    def add_user(self, username, password):
        self.click(self.add_user_heading)
        self.fill(self.new_username, username)
        self.fill(self.new_user_password, password)
        self.click(self.user_role_option_one)
        self.click(self.user_role_option_two)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.add_button)

    def delete_user(self, username):
        self.select_option(self.username_select, username)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.delete_button)

    def update_user_password(self, username, password):
        self.select_option(self.username_select, username)
        self.click(self.edit_button)
        self.fill(self.edit_password, password)
        self.click(self.edit_user_option)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.save_button)
