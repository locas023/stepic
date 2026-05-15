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
    browser.get("http://suninjuly.github.io/get_attribute.html")

    # 1) Найти сундук и взять x из атрибута valuex
    treasure = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#treasure")))
    x = treasure.get_attribute("valuex")

    # 2) Посчитать ответ
    y = calc(x)

    # 3) Ввести ответ
    browser.find_element(By.CSS_SELECTOR, "#answer").send_keys(y)

    # 4) Checkbox + radiobutton
    browser.find_element(By.CSS_SELECTOR, "#robotCheckbox").click()
    browser.find_element(By.CSS_SELECTOR, "#robotsRule").click()

    # 5) Submit
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Если появится alert с кодом — выведем его
    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()

finally:
    # Закомментируй, если хочешь посмотреть результат вручную
    browser.quit()