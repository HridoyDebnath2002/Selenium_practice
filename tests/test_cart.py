import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.mark.smoke
def test_add_backpack_to_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    page = ProductsPage(driver)
    page.click(page.ADD_BACKPACK)
    assert page.text(page.BADGE) == "1"
    page.click(page.CART)
    assert page.text(page.ITEM) == "Sauce Labs Backpack"
