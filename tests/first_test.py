from playwright.sync_api import Page, expect
from tests.conftest import Config


def test_open_home_page(page: Page, configs: Config):
    page.goto(configs.base_url)
    expect(page.locator('a[href="/me"]')).to_be_visible()


def test_login_me(login_me):
    pass


def test_login_events(login_event):
    pass


def test_log_out(login_me, log_out):
    pass


def test_login_without_email(page: Page, configs: Config):
    page.goto(configs.login_me_url)
    page.get_by_test_id("signin-otp-submit").click()

    expect(page.get_by_test_id("signin-email-error")).to_be_visible()


def test_create_new_community(login_me, create_community):
    pass



