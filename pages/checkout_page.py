from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def complete(self, first, last, postal):
        self.click((By.ID, "checkout"))
        for field, value in [("first-name", first), ("last-name", last), ("postal-code", postal)]:
            self.type_text((By.ID, field), value)
        self.click((By.ID, "continue"))
        self.click((By.ID, "finish"))
        return self.text((By.CSS_SELECTOR, "[data-test='complete-header']"))
