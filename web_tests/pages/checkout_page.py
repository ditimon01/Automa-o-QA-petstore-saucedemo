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
        self.wait = WebDriverWait(driver, 30)

    def fill(self):
        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )

        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys("Vinicius")

        self.driver.find_element(*self.LAST_NAME).send_keys("Azevedo")
        self.driver.find_element(*self.POSTAL_CODE).send_keys("64000-000")

        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE)
        ).click()

        self.wait.until(
            EC.url_contains("checkout-step-two.html")
        )

    def finish(self):
        finish_button = self.wait.until(
            EC.presence_of_element_located(self.FINISH)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            finish_button
        )

        self.wait.until(
            EC.element_to_be_clickable(self.FINISH)
        ).click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_HEADER)
        ).text