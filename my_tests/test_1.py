import allure
import pytest

@pytest.fixture(scope='module')
def setup_and_teardown(request):
    print("Подготовка")
    resource = {"connected": True}
    def clear_connection():
        print("Очистка")
        resource["connected"] = False
        print("")

    request.addfinalizer(clear_connection)
    return resource

def test_connection(setup_and_teardown):
    with allure.step("Первый шаг первого теста"):
        assert setup_and_teardown["connected"] == True

    with allure.step("Второй шаг первого теста"):
        pass

def test_connection_1(setup_and_teardown):
    assert setup_and_teardown["connected"] == True