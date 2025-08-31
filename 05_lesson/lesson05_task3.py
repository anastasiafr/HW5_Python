from time import sleep
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))

# Открыть страницу
driver.get("http://the-internet.herokuapp.com/inputs")

# Находим поле ввода на странице
input_field = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.TAG_NAME, "input"))
)

# Ввести в поле текст Sky
input_field.send_keys("Sky")
sleep(3)

# Очистить поле
input_field.clear()
sleep(3)

# Ввести текст "Pro"
input_field.send_keys("Pro")


sleep(5)
driver.quit()
