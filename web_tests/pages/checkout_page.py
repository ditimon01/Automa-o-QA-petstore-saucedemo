from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")

    FINISH = (By.ID, "finish")

    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def fill(self):
        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )

        first_name = self.wait.until(
            EC.element_to_be_clickable(self.FIRST_NAME)
        )

        last_name = self.wait.until(
            EC.element_to_be_clickable(self.LAST_NAME)
        )

        postal_code = self.wait.until(
            EC.element_to_be_clickable(self.POSTAL_CODE)
        )

        actions = ActionChains(self.driver)

        actions.click(first_name).send_keys("Vinicius")
        actions.click(last_name).send_keys("Azevedo")
        actions.click(postal_code).send_keys("64000")
        actions.perform()

        try:
            self.wait.until(
                lambda driver:
                    driver.find_element(*self.FIRST_NAME).get_dom_property("value") == "Vinicius"
                    and driver.find_element(*self.LAST_NAME).get_dom_property("value") == "Azevedo"
                    and driver.find_element(*self.POSTAL_CODE).get_dom_property("value") == "64000"
            )

        except TimeoutException:
            print(
                "First Name value:",
                self.driver.find_element(*self.FIRST_NAME).get_dom_property("value")
            )
            print(
                "Last Name value:",
                self.driver.find_element(*self.LAST_NAME).get_dom_property("value")
            )
            print(
                "Postal Code value:",
                self.driver.find_element(*self.POSTAL_CODE).get_dom_property("value")
            )
            raise

        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE)
        )

        continue_button.click()

        try:
            self.wait.until(
                EC.url_contains("checkout-step-two.html")
            )

        except TimeoutException:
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