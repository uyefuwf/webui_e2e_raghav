from pages.base_page import BasePage


class VideoConfigurationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.video_configuration_tab = self.locator("#video-config-tab")

        self.rtsp_resolution = self.locator("#rtsp-resolution")
        self.rtsp_format = self.locator("#rtsp-format")
        self.rtsp_bitrate_mode = self.locator("#rtsp-bitratemode")
        self.rtsp_settings = self.get_by_role(
            "group", name="RTSP Streaming Settings"
        )
        self.rtsp_bitrate = self.rtsp_settings.get_by_placeholder(
            "Enter bitrate value"
        )
        self.rtsp_rate_control = self.rtsp_settings.get_by_placeholder("- 100")
        self.rtsp_frame_rate = self.rtsp_settings.get_by_placeholder("- 30")
        self.rtsp_save_button = self.locator("#rtsp-save-btn")

        self.webui_settings = self.get_by_role(
            "group", name="WEBUI Streaming Settings"
        )
        self.webui_resolution = self.locator("#webui-resolution")
        self.webui_rate_control = self.webui_settings.get_by_placeholder("- 100")
        self.webui_save_button = self.locator("#webui-save-btn")

    def open_tab(self):
        self.click(self.video_configuration_tab)

    def configure_rtsp(self):
        self.select_option(self.rtsp_resolution, "1280x720")
        self.select_option(self.rtsp_format, "H265")
        self.select_option(self.rtsp_bitrate_mode, "0")
        self.click(self.rtsp_bitrate)
        self.fill(self.rtsp_bitrate, "100000")

        for _ in range(3):
            self.click(self.rtsp_rate_control)

        for _ in range(4):
            self.click(self.rtsp_frame_rate)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.rtsp_save_button)

    def configure_webui(self):
        self.click(self.get_by_text("WEBUI Streaming Settings"))
        self.select_option(self.webui_resolution, "1920x1080")
        self.click(self.webui_rate_control)
        self.fill(self.webui_rate_control, "66")

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.webui_save_button)
