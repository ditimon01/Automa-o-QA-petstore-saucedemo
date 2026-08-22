from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def add_product(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ADD_BACKPACK)
        ).click()

        self.wait.until(
            EC.text_to_be_present_in_element(self.CART_BADGE, "1")
        )

    def go_to_cart(self):
        cart = self.wait.until(
            EC.element_to_be_clickable(self.CART)
        )

        try:
            cart.click()

            self.wait.until(
                EC.url_contains("cart.html")
            )

        except TimeoutException:
            self.driver.execute_script(
                "arguments[0].click();",
                cart
            )

            self.wait.until(
                EC.url_contains("cart.html")
            )