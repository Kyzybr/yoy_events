import os
from dataclasses import dataclass

import pytest
from dotenv import load_dotenv
from faker import Faker
from playwright.sync_api import Page, expect, sync_playwright

load_dotenv()


@dataclass(frozen=True)
class Config:
    otp: str
    email: str
    base_url: str
    login_me_url: str
    login_events_url: str


@pytest.fixture(scope="session")
def configs():
    return Config(
        otp=os.getenv("OTP"),
        email=os.getenv("EMAIL"),
        base_url=os.getenv("BASE_URL"),
        login_me_url=os.getenv("LOGIN_ME_URL"),
        login_events_url=os.getenv("LOGIN_EVENTS_URL"),
    )

@pytest.fixture(scope="session")
def browser_instance():
    """Shared browser instance for the entire test session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=150, timeout=10000)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def login_me(page: Page, context, configs: Config):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000"
    })
    page.goto(configs.login_me_url)
    page.get_by_test_id("signin-email-input").fill(configs.email)
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(configs.otp)
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()


@pytest.fixture(scope="function")
def login_event(page: Page, context, configs: Config):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000",
    })
    page.goto(configs.login_events_url)
    page.locator("a.inline-flex.items-center.justify-center.h-9.rounded-full").click()
    page.get_by_test_id("signin-email-input").fill(configs.email)
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(configs.otp)
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()


@pytest.fixture(scope="function")
def create_community(page: Page):
    fake = Faker()
    community_name = fake.company()
    page.locator('a[href="/me"]').click()
    page.locator('a[href="/communities/new"]').click()
    page.get_by_test_id("community-name-input").fill(community_name)
    page.get_by_test_id("community-create-submit").click()

    expect(page.get_by_test_id("community-admin-link")).to_be_visible()


@pytest.fixture(scope="function")
def log_out(page: Page):
    page.locator('a[href="/me"]').click()
    page.get_by_test_id("logout-btn").click()
    page.locator('a[href="/me"]').click()

    expect(page.get_by_test_id("signin-returntohint")).to_be_visible()
