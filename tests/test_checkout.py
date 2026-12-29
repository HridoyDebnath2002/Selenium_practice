import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_page import CheckoutPage

@pytest.mark.smoke
def test_checkout(driver, demo_user):
    LoginPage(driver).login(demo_user["username"], demo_user["password"])
    products = ProductsPage(driver)
    products.click(products.ADD_BACKPACK)
    products.click(products.CART)
    assert CheckoutPage(driver).complete(demo_user["first_name"], demo_user["last_name"], demo_user["postal_code"]) == "Thank you for your order!"
