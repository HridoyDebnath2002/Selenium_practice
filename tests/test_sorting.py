import pytest
from decimal import Decimal
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.mark.regression
@pytest.mark.parametrize("option,reverse", [("az", False), ("za", True), ("lohi", False), ("hilo", True)])
def test_product_sorting(driver, demo_user, option, reverse):
    LoginPage(driver).login(demo_user["username"], demo_user["password"])
    page = ProductsPage(driver)
    locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']" if option in ("az", "za") else "[data-test='inventory-item-price']")
    page.wait.until(EC.visibility_of_all_elements_located(locator))
    Select(driver.find_element(By.CSS_SELECTOR, "[data-test='product-sort-container']")).select_by_value(option)
    values = [element.text for element in driver.find_elements(*locator)]
    if option in ("lohi", "hilo"):
        values = [Decimal(value.replace("$", "")) for value in values]
    assert len(values) > 1
    assert values == sorted(values, reverse=reverse)
