# # 1 вариант
# from selenium import webdriver
#
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
#
#
# driver = webdriver.Chrome()
# driver.implicitly_wait(10)
# driver.get(url="https://example.com")
# search_box = driver.find_element(by=By.XPATH, value="//h1[text() = 'Example Domain']")
# assert search_box
# driver.quit()