from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")

    FINISH = (By.ID, "finish")

    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def fill(self):
        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )

        first_name = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        )
        last_name = self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        )
        postal_code = self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
        )

        first_name.clear()
        first_name.send_keys("Vinicius")

        last_name.clear()
        last_name.send_keys("Azevedo")

        postal_code.clear()
        postal_code.send_keys("64000")

        self.wait.until(
            lambda driver:
                first_name.get_attribute("value") == "Vinicius"
                and last_name.get_attribute("value") == "Azevedo"
                and postal_code.get_attribute("value") == "64000"
        )

        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE)
        )

        continue_button.click()

        try:
            self.wait.until(
                EC.url_contains("checkout-step-two.html")
            )
        except:
            print(f"Current URL: {self.driver.current_url}")

            errors = self.driver.find_elements(*self.ERROR_MESSAGE)

            if errors:
                print(f"Checkout error: {errors[0].text}")

            raise

    def finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH)
        ).click()

        self.wait.until(
            EC.url_contains("checkout-complete.html")
        )

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_HEADER)
        ).text