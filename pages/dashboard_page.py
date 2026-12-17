
from pages.base_page import BasePage


class DashboardPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Dashboard navigation locators
        self.camera_configuration = self.get_by_role(
            "link", name="Camera Configuration"
        )

        self.system_information = self.get_by_role(
            "link", name="System Information"
        )

        self.certificate_tab = self.locator(
            "#certificate-tab"
        )

        self.video_configuration = self.get_by_role(
            "link", name="Video Configuration"
        )

        self.recording_configuration = self.get_by_role(
            "link", name="Recording Configuration"
        )

        self.motion_event_tab = self.locator(
            "#motion-event-tab"
        )

        self.firmware_update = self.get_by_role(
            "link", name="Firmware Update"
        )

        self.factory_default = self.get_by_role(
            "link", name="Factory Default"
        )

        self.rtsp_manager = self.get_by_role(
            "link", name="RTSP Manager"
        )

        self.accounts = self.get_by_role(
            "link", name="Accounts"
        )

        self.network_configuration = self.get_by_role(
            "link", name="Network Configuration"
        )

        self.system_log = self.get_by_role(
            "link", name="System Log"
        )

        self.logout_button = self.get_by_role(
            "button", name="Logout"
        )

    # Dashboard navigation methods

    def open_camera_configuration(self):
        self.click(self.camera_configuration)

    def open_system_information(self):
        self.click(self.system_information)

    def open_certificate_tab(self):
        self.click(self.certificate_tab)

    def open_video_configuration(self):
        self.click(self.video_configuration)

    def open_recording_configuration(self):
        self.click(self.recording_configuration)

    def open_motion_event_tab(self):
        self.click(self.motion_event_tab)

    def open_firmware_update(self):
        self.click(self.firmware_update)

    def open_factory_default(self):
        self.click(self.factory_default)

    def open_rtsp_manager(self):
        self.click(self.rtsp_manager)

    def open_accounts(self):
        self.click(self.accounts)

    def open_network_configuration(self):
        self.click(self.network_configuration)

    def open_system_log(self):
        self.click(self.system_log)

    def logout(self):
        self.click(self.logout_button)
