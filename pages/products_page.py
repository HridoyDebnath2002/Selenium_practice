from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductsPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    ITEM = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
