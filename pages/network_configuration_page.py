from pages.base_page import BasePage


class NetworkConfigurationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.mode_control = self.locator("span").nth(2)
        self.static_mode = self.locator("label").filter(
            has_text="Static"
        ).locator("span")
        self.ip_address = self.get_by_role("textbox", name="192.168.1.10")
        self.subnet_mask = self.get_by_role(
            "textbox", name="255.255.255.0"
        )
        self.gateway = self.get_by_role(
            "textbox", name="192.168.1.1", exact=True
        )
        self.primary_dns = self.get_by_role("textbox", name="8.8.8.8")
        self.secondary_dns = self.get_by_role("textbox", name="8.8.4.4")
        self.ipv4_set_button = self.get_by_role("button", name="IPv4 Set")
        self.ipv6_configuration = self.get_by_text("IPv6 Configuration")
        self.onvif_mode = self.locator(
            "#onvif-mode-group > label:nth-child(2) > .radio-checkmark"
        )
        self.protocol_mode = self.locator(
            "#protocol-mode-group > label > .radio-checkmark"
        ).first
        self.ntp_mode = self.locator(
            "#ntp-mode > label > .radio-checkmark"
        ).first

    def configure_ipv4(self):
        self.click(self.mode_control)
        self.click(self.static_mode)
        self.click(self.ip_address)
        self.fill(self.ip_address, "192.168.1.7")
        self.click(self.subnet_mask)
        self.click(self.gateway)
        self.fill(self.gateway, "192.168.1.1")
        self.click(self.primary_dns)
        self.fill(self.primary_dns, "192.168.1.1")
        self.click(self.secondary_dns)
        self.fill(self.secondary_dns, "192.168.1.1")

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.ipv4_set_button)

    def configure_ipv6(self):
        self.click(self.ipv6_configuration)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.onvif_mode)

        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.click(self.protocol_mode)
        self.click(self.ntp_mode)
