from pages.base_page import BasePage


class RtspManagerPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.rtsps_option = self.locator("label").filter(
            has_text="RTSPS"
        ).locator("span")
        self.disabled_option = self.locator("label").filter(
            has_text="Disabled"
        ).locator("span")
        self.rtsp_tab = self.get_by_text("RTSP", exact=True)

    def enable_rtsps(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.rtsps_option)

    def select_disabled_option(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.disabled_option)

    def open_rtsp_tab(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.rtsp_tab)
