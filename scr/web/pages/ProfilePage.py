from time import sleep

from faker.proxy import Faker
from playwright.sync_api import Page, expect

fake = Faker()


class ProfilePage:
    def __init__(self, page: Page):
        self.page = page


    def click_existing_community(self):
        self.page.locator('a[href^="/"][class*="border"]').first.click()
        return self

    def fill_first_name(self):
        expect(self.page.get_by_test_id("profile-first-name")).to_be_visible()
        self.page.get_by_test_id("profile-first-name").fill(fake.first_name())
        sleep(1)
        return self

    def fill_last_name(self):
        expect(self.page.get_by_test_id("profile-last-name")).to_be_visible()
        self.page.get_by_test_id("profile-last-name").fill(fake.last_name())
        return self

    def click_profile_save(self):
        self.page.get_by_test_id("profile-save").click()
        expect(self.page.get_by_test_id("profile-flash")).to_be_visible()
        return self

    def click_settings_profile(self):
        expect(self.page.get_by_test_id("me-complete-profile")).to_be_visible()
        self.page.get_by_test_id("me-complete-profile").click()
        return self

    def click_create_community(self):
        self.page.locator('a[href="/communities/new"]').click()
        return self

    def add_community_name(self):
        self.page.get_by_test_id("community-name-input").fill(fake.company())
        return self

    def click_add_community(self):
        self.page.get_by_test_id("community-create-submit").click()
        expect(self.page.get_by_test_id("community-admin-link")).to_be_visible()
        return self


