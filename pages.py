from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver import Keys
from helpers import retrieve_phone_code

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    initial_order_button = (By.XPATH, "//button[@class='button round' and text()='Pedir un taxi']")
    comfort_tariff = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']")
    phone_button = (By.CLASS_NAME, "np-button")
    phone_input = (By.ID, "phone")
    next_button = (By.XPATH, "//button[text()='Siguiente']")
    code_input = (By.ID, "code")
    submit_button = (By.XPATH, "//button[text()='Confirmar']")
    payment_method_button = (By.CLASS_NAME, "pp-button")
    add_card_option = (By.XPATH, "//div[contains(@class,'pp-row') and contains(.,'Agregar tarjeta')]")
    card_number_input = (By.ID, "number")
    card_code_input = (By.XPATH, "//div[@class='card-code-input']//input[@id='code']")
    add_card_submit_button = (By.XPATH, "//button[@class='button full' and text()='Agregar']")
    close_payment_modal_button = (By.XPATH,
                                  "//div[contains(@class, 'section active')]//button[@class='close-button section-close']")

#comentario al conductor
    comment_field = (By.ID, "comment")
    ice_cream_plus = (By.XPATH,
                      "//div[@class='r-counter-label' and text()='Helado']/following-sibling::div//div[@class='counter-plus']")
    blanket_toggle = (By.XPATH,
                      "//div[@class='r-sw-label' and text()='Manta y pañuelos']/following-sibling::div//div[@class='switch']")
    final_order_button = (By.CLASS_NAME, "smart-button")
    #solicitud final para solicitar el taxi
    search_modal_title = (By.CLASS_NAME, "order-header-title")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_initial_order_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.initial_order_button)
        )
        self.driver.find_element(*self.initial_order_button).click()

    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff)
        )
        self.driver.find_element(*self.comfort_tariff).click()

    def fill_phone(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.phone_button)
        )
        self.driver.find_element(*self.phone_button).click()
        self.driver.find_element(*self.phone_input).send_keys(phone_number)
        self.driver.find_element(*self.next_button).click()
        code = retrieve_phone_code(self.driver)
        self.driver.find_element(*self.code_input).send_keys(code)
        self.driver.find_element(*self.submit_button).click()

    def add_card(self, number, code):

        wait = WebDriverWait(self.driver, 15)

            # Abrir ventana emergente de metodo de pago
            wait.until(
                expected_conditions.element_to_be_clickable(self.payment_method_button)
            ).click()

            # Agregar tarjeta
            wait.until(
                expected_conditions.element_to_be_clickable(self.add_card_option)
            ).click()

            # Número de tarjeta
            number_input = wait.until(
                expected_conditions.visibility_of_element_located(self.card_number_input)
            )
            number_input.clear()
            number_input.send_keys(number)

            # CVV
            code_input = wait.until(
                expected_conditions.visibility_of_element_located(self.card_code_input)
            )
            code_input.clear()
            code_input.send_keys(code)

            # cierre automatico
            code_input.send_keys(Keys.TAB)

            # Botón Agregar
            wait.until(
                expected_conditions.element_to_be_clickable(self.add_card_submit_button)
            ).click()

            # Esperar que aparezca la X
            close_btn = wait.until(
                expected_conditions.element_to_be_clickable(self.close_payment_modal_button)
            )
            close_btn.click()

            # Esperar que el modal desaparezca
            wait.until(
                expected_conditions.invisibility_of_element_located(self.close_payment_modal_button)
            )


    def write_message_to_driver(self, message):
        self.driver.find_element(*self.comment_field).send_keys(message)

    def request_blanket_and_tissues(self):
        element = self.driver.find_element(*self.blanket_toggle)
        self.driver.execute_script("arguments[0].click();", element)

    def add_ice_cream(self, quantity=2):
        for _ in range(quantity):
            self.driver.find_element(*self.ice_cream_plus).click()

    def click_final_order_button(self):
        self.driver.find_element(*self.final_order_button).click()

    def wait_for_search_modal(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(self.search_modal_title)
        )

