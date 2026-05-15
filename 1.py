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
    browser.get("https://suninjuly.github.io/math.html")

    # 1) Считать x (важно: через .text)
    x_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#input_value"))).text

    # 2) Посчитать y
    y = calc(x_text)

    # 3) Ввести ответ в поле
    answer_input = browser.find_element(By.CSS_SELECTOR, "#answer")
    answer_input.send_keys(y)

    # 4) Отметить checkbox
    robot_checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    robot_checkbox.click()

    # 5) Выбрать radiobutton
    robots_rule_radio = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    robots_rule_radio.click()

    # 6) Нажать Submit
    submit_btn = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_btn.click()

    # Если на Stepik появится alert с кодом — он останется на экране,
    # можно добавить ожидание/чтение alert при необходимости.

finally:
    # Закрытие можно закомментировать, если нужно вручную скопировать код из alert
    # browser.quit()
    pass