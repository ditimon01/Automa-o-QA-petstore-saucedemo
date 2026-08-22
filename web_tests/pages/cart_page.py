from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def checkout(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT)
        )

        button.click()

        try:
            self.wait.until(
                EC.url_contains("checkout-step-one.html")
            )
        except TimeoutException:
            self.driver.execute_script(
                "arguments[0].click();",
                button
            )

            self.wait.until(
                EC.url_contains("checkout-step-one.html")
            )