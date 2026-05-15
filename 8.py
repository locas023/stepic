import math
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


browser = webdriver.Chrome()
wait = WebDriverWait(browser, 12)  # минимум 12 секунд

try:
    browser.get("http://suninjuly.github.io/explicit_wait2.html")

    # 1) Ждём, пока цена станет $100
    wait.until(EC.text_to_be_present_in_element((By.ID, "price"), "$100"))

    # 2) Нажать Book
    browser.find_element(By.ID, "book").click()

    # 3) Решить капчу
    x = wait.until(EC.visibility_of_element_located((By.ID, "input_value"))).text
    y = calc(x)

    browser.find_element(By.ID, "answer").send_keys(y)
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # 4) Считать ответ из alert
    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()

finally:
    browser.quit()