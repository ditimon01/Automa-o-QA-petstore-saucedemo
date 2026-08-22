from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    USER = (By.ID, "user-name")
    PASS = (By.ID, "password")
    BTN = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)

        self.wait.until(
            EC.visibility_of_element_located(self.USER)
        )

    def login(self, user, password):
        self.wait.until(
            EC.visibility_of_element_located(self.USER)
        ).send_keys(user)

        self.wait.until(
            EC.visibility_of_element_located(self.PASS)
        ).send_keys(password)

        self.wait.until(
            EC.element_to_be_clickable(self.BTN)
        ).click()

        self.wait.until(
            EC.url_contains("inventory.html")
        )