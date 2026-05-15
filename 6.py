import math
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


browser = webdriver.Chrome()
wait = WebDriverWait(browser, 10)

try:
    browser.get("http://suninjuly.github.io/alert_accept.html")

    # 1) Нажать кнопку
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 2) Принять confirm
    wait.until(EC.alert_is_present())
    browser.switch_to.alert.accept()

    # 3) На новой странице решить капчу
    x = wait.until(EC.visibility_of_element_located((By.ID, "input_value"))).text
    y = calc(x)

    browser.find_element(By.ID, "answer").send_keys(y)
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # 4) Забрать код из alert
    wait.until(EC.alert_is_present())
    alert = browser.switch_to.alert
    print(alert.text)
    alert.accept()

finally:
    browser.quit()