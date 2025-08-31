from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

# Открыть браузер Google Chrome
driver.get("https://google.com")

# Перейти на страницу
driver.get("http://uitestingplayground.com/dynamicid")

# Кликнуть на синюю кнопку
wait = WebDriverWait(driver, 10)
blue_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn.btn-primary")))
blue_button.click()


sleep(5)
driver.quit()
