from pages.base_page import BasePage


class SystemInformationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.device_type = self.get_by_text("Device Type")
        self.model = self.page.locator(
            "#main-content div"
        ).filter(has_text="Model")
        self.ip_address_mode = self.get_by_text("IP Address Mode")
        self.ipv4_address = self.get_by_text("IPv4 Address")
        self.ipv6_address_scope = self.page.locator(
            "#main-content div"
        ).filter(has_text="IPv6 Address Scope:Link")
        self.mac_address = self.get_by_text("MAC Address")
        self.firmware_version = self.get_by_text("Firmware Version")
        self.serial_number = self.page.locator(
            "#main-content div"
        ).filter(has_text="Serial Number")
        self.web_app_version_row = self.page.locator(
            "#main-content div"
        ).filter(has_text="Web App Version")
        self.web_app_version = self.get_by_text("Web App Version")

    def inspect_device_type(self):
        self.click(self.device_type)

    def inspect_model(self):
        self.click(self.model)

    def inspect_ip_address_mode(self):
        self.click(self.ip_address_mode)

    def inspect_ipv4_address(self):
        self.click(self.ipv4_address)

    def inspect_ipv6_address_scope(self):
        self.click(self.ipv6_address_scope)

    def inspect_mac_address(self):
        self.click(self.mac_address)

    def inspect_firmware_version(self):
        self.click(self.firmware_version)

    def inspect_serial_number(self):
        self.click(self.serial_number)

    def inspect_web_app_version_row(self):
        self.click(self.web_app_version_row)

    def inspect_web_app_version(self):
        self.click(self.web_app_version)
