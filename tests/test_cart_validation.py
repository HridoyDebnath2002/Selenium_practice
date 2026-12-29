import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.mark.regression
def test_remove_product(driver, demo_user):
    LoginPage(driver).login(demo_user["username"], demo_user["password"])
    page = ProductsPage(driver)
    page.click(page.ADD_BACKPACK)
    page.click(page.CART)
    page.click((By.ID, "remove-sauce-labs-backpack"))
    assert page.wait.until(EC.invisibility_of_element_located(page.ITEM))
    assert page.wait.until(EC.invisibility_of_element_located(page.BADGE))

@pytest.mark.regression
def test_two_products(driver, demo_user):
    LoginPage(driver).login(demo_user["username"], demo_user["password"])
    page = ProductsPage(driver)
    page.click(page.ADD_BACKPACK)
    page.click((By.ID, "add-to-cart-sauce-labs-bike-light"))
    assert page.text(page.BADGE) == "2"
    page.click(page.CART)
    names = {element.text for element in page.wait.until(EC.visibility_of_all_elements_located(page.ITEM))}
    assert names == {"Sauce Labs Backpack", "Sauce Labs Bike Light"}
