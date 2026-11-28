import pytest
from playwright.sync_api import expect
from utils.data_reader import read_json

@pytest.mark.smoke
def test_valid_login(login_page):
    data = read_json("test_data/login_data.json")
    user = data["valid_user"]

    login_page.navigate()

    login_page.login(user["username"], user["password"])
    expect(login_page.page).to_have_url("https://practicetestautomation.com/practice-test-login/")
