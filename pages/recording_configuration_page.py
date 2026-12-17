from pages.base_page import BasePage


class RecordingConfigurationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.recording_tab = self.locator("#record-config-tab")

        self.high_resolution = self.locator("#high-resolution")
        self.high_format = self.locator("#high-format")
        self.high_bitrate_mode = self.locator("#high-bitratemode")
        self.high_settings = self.get_by_role(
            "group", name="High Resolution Recording"
        )
        self.high_rate_control = self.high_settings.get_by_placeholder("- 100")
        self.high_frame_rate = self.high_settings.get_by_placeholder("- 30")
        self.high_save_button = self.locator("#high-save-btn")

        self.recording_form = self.locator("form")
        self.low_resolution = self.locator("#low-resolution")
        self.low_settings = self.get_by_role(
            "group", name="Low Resolution Recording"
        )
        self.low_bitrate = self.low_settings.get_by_placeholder("Enter bitrate")
        self.low_frame_rate = self.low_settings.get_by_placeholder("- 30")
        self.low_save_button = self.locator("#low-save-btn")

    def open_tab(self):
        self.click(self.recording_tab)

    def configure_high_resolution(self):
        self.select_option(self.high_resolution, "1280x720")
        self.select_option(self.high_format, "H264")
        self.select_option(self.high_bitrate_mode, "0")
        self.click(self.high_rate_control)
        self.click(self.high_frame_rate)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.high_save_button)

    def configure_low_resolution(self):
        self.click(self.recording_form)
        self.select_option(self.low_resolution, "1920x1080")
        self.click(self.low_bitrate)
        self.fill(self.low_bitrate, "100000")
        self.click(self.low_settings)
        self.click(self.low_frame_rate)
        self.fill(self.low_frame_rate, "27")

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.low_save_button)
