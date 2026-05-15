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
    browser.get("http://suninjuly.github.io/redirect_accept.html")

    # 1) Нажать кнопку, откроется новая вкладка
    browser.find_element(By.CSS_SELECTOR, "button.trollface").click()

    # 2) Переключиться на новую вкладку
    wait.until(lambda d: len(d.window_handles) == 2)
    browser.switch_to.window(browser.window_handles[1])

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