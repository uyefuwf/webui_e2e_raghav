import os

import pytest

from pages.accounts_page import AccountsPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.config import Config


@pytest.mark.skipif(
    os.getenv("RUN_ACCOUNT_MUTATION_TESTS") != "1",
    reason="Set RUN_ACCOUNT_MUTATION_TESTS=1 to run account mutation actions.",
)
def test_accounts(page):
    Config.validate()

    account_test_username = os.getenv("ACCOUNT_TEST_USERNAME")
    account_test_password = os.getenv("ACCOUNT_TEST_PASSWORD")
    account_edit_username = os.getenv("ACCOUNT_EDIT_USERNAME")
    account_edit_password = os.getenv("ACCOUNT_EDIT_PASSWORD")
    missing = [
        name
        for name, value in (
            ("ACCOUNT_TEST_USERNAME", account_test_username),
            ("ACCOUNT_TEST_PASSWORD", account_test_password),
            ("ACCOUNT_EDIT_USERNAME", account_edit_username),
            ("ACCOUNT_EDIT_PASSWORD", account_edit_password),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            f"Missing environment variables: {', '.join(missing)}"
        )
    if account_test_username == account_edit_username:
        raise RuntimeError(
            "ACCOUNT_TEST_USERNAME and ACCOUNT_EDIT_USERNAME must differ."
        )

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    accounts = AccountsPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_accounts()

    accounts.verify_short_password_rejected(Config.PASSWORD)
    accounts.add_user(account_test_username, account_test_password)
    accounts.delete_user(account_test_username)
    accounts.update_user_password(
        account_edit_username, account_edit_password
    )
