from pages.base_page import BasePage


class CertificatePage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.certificate_tab = self.locator("#certificate-tab")
        self.choose_file = self.get_by_text("Choose a File")
        self.upload_button = self.get_by_role("button", name="Upload")
        self.download_button = self.get_by_role("button", name="Download")
        self.common_name = self.get_by_role(
            "textbox", name="e.g. server FQDN or YOUR name"
        )
        self.organizational_unit = self.get_by_role(
            "textbox", name="e.g., section"
        )
        self.organization = self.get_by_role(
            "textbox", name="e.g., company name"
        )
        self.city = self.get_by_role("textbox", name="e.g., city")
        self.state_or_province = self.get_by_role("textbox", name="Full name")
        self.country_code = self.get_by_role("textbox", name="letter code")
        self.validity_days = self.get_by_placeholder("e.g., 365")
        self.generate_button = self.locator("#generateBtn")

    def open_tab(self):
        self.click(self.certificate_tab)

    def upload_file(self, file_path):
        with self.page.expect_file_chooser() as chooser_info:
            self.click(self.choose_file)
        chooser_info.value.set_files(file_path)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.upload_button)

    def download_certificate(self):
        with self.page.expect_download() as download_info:
            self.click(self.download_button)
        return download_info.value

    def generate_certificate(self):
        self.fill(self.common_name, "agu")
        self.fill(self.organizational_unit, "econ")
        self.fill(self.organization, "econ")
        self.fill(self.city, "chennai")
        self.fill(self.state_or_province, "tn")
        self.fill(self.country_code, "in")
        self.fill(self.validity_days, "344")

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.generate_button)
