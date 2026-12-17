from pages.base_page import BasePage


class SystemLogPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.download_button = self.get_by_role("button", name="Download")
        self.delete_button = self.get_by_role("button", name="Delete")

    def download_system_log(self):
        self.click(self.download_button)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        with self.page.expect_download():
            self.click(self.download_button)

    def delete_system_log(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.delete_button)
