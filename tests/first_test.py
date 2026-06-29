import time
import click
from playwright.sync_api import Page, expect



def test_open_home_pege(page: Page):
    page.goto("https://test.yoy.events")

    expect(page.locator('a[href="/me"]')).to_be_visible()


def test_send_2fa(page: Page):
    page.goto("https://test.yoy.events")

    page.locator('a[href="/me"]').click()
    page.get_by_test_id("signin-email-input").fill("eustoma090@gmail.com")
    page.get_by_test_id("signin-otp-submit").click()

    expect(page.get_by_test_id("signin-code-blocked")).to_be_visible()
    time.sleep(3)


def test_login_without_email_shows_error(page: Page):
    page.goto("https://test.yoy.events")

    page.locator('a[href="/me"]').click()
    page.get_by_test_id("signin-otp-submit").click()

    expect(page.get_by_test_id("signin-email-error")).to_be_visible()

    time.sleep(3)


