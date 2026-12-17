from pages.base_page import BasePage


class FirmwareUpdatePage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.choose_file = self.get_by_text("Choose a File")
        self.upgrade_button = self.get_by_role("button", name="Upgrade")
        self.current_firmware_version = self.get_by_role(
            "button", name="Current Firmware Version"
        )
        self.last_update_status = self.get_by_role(
            "button", name="Last Firmware Update Status"
        )
        self.close_button = self.get_by_role("button", name="Close")

    def upload_firmware_file(self, file_path):
        with self.page.expect_file_chooser() as chooser_info:
            self.click(self.choose_file)
        chooser_info.value.set_files(file_path)

    def upgrade(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.upgrade_button)

    def inspect_current_firmware_version(self):
        self.click(self.current_firmware_version)
        self.click(self.close_button)

    def inspect_last_update_status(self):
        self.click(self.last_update_status)
        self.click(self.close_button)
