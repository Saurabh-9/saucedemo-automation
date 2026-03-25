from src.pages.base_page import BasePage

class CartPage(BasePage):
    CART_ITEMS = ".cart_item"
    REMOVE_BUTTON = ".btn_secondary"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"
    CHECKOUT_BUTTON = "#checkout"

    def get_cart_item_count(self):
        items = self.page.query_selector_all(self.CART_ITEMS)
        return len(items)

    def remove_item(self, item_index=0):
        buttons = self.page.query_selector_all(self.REMOVE_BUTTON)
        if buttons:
            buttons[item_index].click()

    def continue_shopping(self):
        self.click_element(self.CONTINUE_SHOPPING_BUTTON)

    def proceed_to_checkout(self):
        self.click_element(self.CHECKOUT_BUTTON)