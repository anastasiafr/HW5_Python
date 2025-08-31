from time import sleep
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))


# Открыть страницу
driver.get("http://the-internet.herokuapp.com/login")

# Ввести username
username_input = driver.find_element(By.ID, "username")
username_input.send_keys("tomsmith")
sleep(3)

# Ввести password
password_input = driver.find_element(By.ID, "password")
password_input.send_keys("SuperSecretPassword!")
sleep(3)

# Нажать кнопку Login
login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()
sleep(3)

# Ждем появления сообщения
wait = WebDriverWait(driver, 10)
success_message = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.flash.success")))

# Вывести текст зеленой плашки
print(success_message.text)
sleep(3)


driver.quit()
