from src.pages.base_page import BasePage

class ProductPage(BasePage):
    SORT_DROPDOWN = ".product_sort_container"
    INVENTORY_ITEMS = ".inventory_item"
    ADD_TO_CART_BUTTON = ".btn_inventory"
    REMOVE_BUTTON = ".btn_secondary"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"

    def sort_products(self, option):
        self.page.select_option(self.SORT_DROPDOWN, option)

    def add_item_to_cart(self, item_index=0):
        buttons = self.page.query_selector_all(self.ADD_TO_CART_BUTTON)
        if buttons:
            buttons[item_index].click()

    def remove_item_from_cart(self, item_index=0):
        buttons = self.page.query_selector_all(self.REMOVE_BUTTON)
        if buttons:
            buttons[item_index].click()

    def get_cart_badge_count(self):
        badge = self.page.query_selector(self.CART_BADGE)
        return badge.text_content() if badge else "0"

    def go_to_cart(self):
        self.click_element(self.CART_LINK)

    def get_product_names(self):
        names = self.page.query_selector_all(".inventory_item_name")
        return [name.text_content() for name in names]

    def get_product_prices(self):
        prices = self.page.query_selector_all(".inventory_item_price")
        return [float(price.text_content().replace('$', '')) for price in prices]