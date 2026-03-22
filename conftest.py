import allure
import pytest
from selenium import webdriver



@pytest.fixture(scope='function')
def driver_init():
    with allure.step("Создаем сессию драйвера"):
        driver_init = webdriver.Chrome()
    yield driver_init
    driver_init.quit()


@pytest.fixture(scope='module')
def setup_and_teardown(request):
    print("Подготовка")
    resource = {"connected": True}

    def clear_connection():
        print("Очистка")
        resource["connected"] = False

    request.addfinalizer(clear_connection)
