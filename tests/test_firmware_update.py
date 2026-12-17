from pathlib import Path

from pages.dashboard_page import DashboardPage
from pages.firmware_update_page import FirmwareUpdatePage
from pages.login_page import LoginPage
from utilities.config import Config


def test_firmware_update(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    firmware_update = FirmwareUpdatePage(page)
    upload_file = Path(__file__).parent / "fixtures" / "bugs_snider.txt"

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_firmware_update()

    firmware_update.upload_firmware_file(str(upload_file))
    firmware_update.upgrade()
    firmware_update.inspect_current_firmware_version()
    firmware_update.inspect_last_update_status()
