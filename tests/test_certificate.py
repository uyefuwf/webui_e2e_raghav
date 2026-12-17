from pathlib import Path

from pages.certificate_page import CertificatePage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.config import Config


def test_certificate_tab(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    certificate = CertificatePage(page)
    upload_file = Path(__file__).parent / "fixtures" / "bugs_snider.txt"

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    certificate.open_tab()

    certificate.upload_file(str(upload_file))
    certificate.download_certificate()
    certificate.generate_certificate()
