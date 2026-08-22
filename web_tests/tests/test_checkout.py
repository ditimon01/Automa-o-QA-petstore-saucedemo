from web_tests.pages.cart_page import CartPage
from web_tests.pages.checkout_page import CheckoutPage
from web_tests.pages.inventory_page import InventoryPage
from web_tests.pages.login_page import LoginPage


def test_buy_product(driver):

    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill()
    checkout.finish()

    assert checkout.get_success_message() == "Thank you for your order!"