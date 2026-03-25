from src.pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    ZIP_CODE_INPUT = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    FINISH_BUTTON = "#finish"
    CANCEL_BUTTON = "#cancel"
    CONFIRMATION_MESSAGE = ".complete-header"

    def enter_first_name(self, name):
        self.fill_text(self.FIRST_NAME_INPUT, name)

    def enter_last_name(self, name):
        self.fill_text(self.LAST_NAME_INPUT, name)

    def enter_zip_code(self, zip_code):
        self.fill_text(self.ZIP_CODE_INPUT, zip_code)

    def fill_checkout_form(self, first_name, last_name, zip_code):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_zip_code(zip_code)

    def click_continue(self):
        self.click_element(self.CONTINUE_BUTTON)

    def click_finish(self):
        self.click_element(self.FINISH_BUTTON)

    def click_cancel(self):
        self.click_element(self.CANCEL_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(self.CONFIRMATION_MESSAGE)