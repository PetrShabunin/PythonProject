from page_object.example_page import ExamplePage
import allure
import pytest

@pytest.mark.example_test
def test_check_test(driver_init):
    page = ExamplePage(driver_init)

    with allure.step("Открываем страницу example.com"):
        page.open_url("https://example.com")

    with allure.step("Ждем текст заголовка на экране"):
        title_text = page.find_title_text()
        assert title_text