import data
import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages import UrbanRoutesPage

class TestUrbanRoutes:
    driver = None
    routes_page = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)

        cls.driver.get(data.urban_routes_url)
        WebDriverWait(cls.driver, 15).until(
            expected_conditions.presence_of_element_located((By.ID, "from"))
        )

        cls.routes_page = UrbanRoutesPage(cls.driver)

    # 1. Establecer Ruta
    def test_1_set_route(self):
        self.routes_page.set_from(data.address_from)
        self.routes_page.set_to(data.address_to)

        assert self.routes_page.get_from() == data.address_from
        assert self.routes_page.get_to() == data.address_to

    # 2. Pedir taxi
    def test_2_start_order(self):
        self.routes_page.click_initial_order_button()

        comfort = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.routes_page.comfort_tariff
            )
        )

        assert comfort.is_displayed()

    # 3. Seleccionar tarifa Comfort
    def test_3_select_comfort(self):
        self.routes_page.select_comfort_tariff()

        phone_btn = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.routes_page.phone_button
            )
        )

        assert phone_btn.is_displayed()

    # 4. Agregar Teléfono
    def test_4_fill_phone(self):
        self.routes_page.fill_phone(data.phone_number)

        payment = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.routes_page.payment_method_button
            )
        )

        assert payment.is_displayed()

    # 5. Agregar Tarjeta
    def test_5_add_card(self):
        self.routes_page.add_card(
            data.card_number,
            data.card_code
        )

        comment = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.routes_page.comment_field
            )
        )

        assert comment.is_displayed()

    # 6. Redactar Mensaje
    def test_6_write_message(self):
        self.routes_page.write_message_to_driver(
            data.message_for_driver
        )

        value = self.driver.find_element(
            By.ID, "comment"
        ).get_attribute("value")

        assert value == data.message_for_driver

    # 7. Extras de mantas y helados
    def test_7_extras(self):
        self.routes_page.request_blanket_and_tissues()
        self.routes_page.add_ice_cream(2)

        # Validar manta activada
        blanket_checkbox = self.driver.find_element(
            By.CSS_SELECTOR,
            ".r-sw-container input"
        )

        assert blanket_checkbox.is_selected()

        # Validar helados = 2
        counter = self.driver.find_element(
            By.CLASS_NAME,
            "counter-value"
        )

        assert counter.text == "2"

    # 8. Pedido final
    def test_8_order_taxi(self):
        self.routes_page.click_final_order_button()
        self.routes_page.wait_for_search_modal()

        title = self.driver.find_element(
            *self.routes_page.search_modal_title
        )

        assert title.is_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
