import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.mark.smoke
def test_valid_login(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert ProductsPage(driver).text(ProductsPage.TITLE) == "Products"

@pytest.mark.regression
@pytest.mark.parametrize("username,password,message", [
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
    ("invalid_user", "wrong_password", "Username and password do not match"),
    ("locked_out_user", "secret_sauce", "locked out"),
])
def test_invalid_login(driver, username, password, message):
    page = LoginPage(driver)
    page.login(username, password)
    assert message in page.text(page.ERROR)
