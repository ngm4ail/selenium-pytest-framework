import pytest
from pages.login_page import LoginPage
from utils.data_reader import get_test_data

@pytest.mark.login
@pytest.mark.parametrize("data", get_test_data())
def test_login(driver, data):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(data["username"], data["password"])
    message = login_page.get_message()

    assert data["expected"].lower() in message.lower()

@pytest.mark.skip
def test_under_development():
    pass