from scr.web.pages.ProfilePage import ProfilePage


def test_edite_profile(page, login_me):
    ((((ProfilePage(page)                     #Chain of invocation pattern
    .click_settings_profile())
    .fill_first_name())
    .fill_last_name())
    .click_profile_save())

def test_add_new_community(page, login_me):
    (((ProfilePage(page)                      #Chain of invocation pattern
    .click_create_community())
    .add_community_name())
    .click_add_community())









