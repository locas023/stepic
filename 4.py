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
    browser.get("https://suninjuly.github.io/execute_script.html")

    x = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#input_value"))).text
    y = calc(x)

    answer = browser.find_element(By.CSS_SELECTOR, "#answer")
    answer.send_keys(y)

    robot_checkbox = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    robots_rule_radio = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    submit_btn = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")

    # прокрутка к кнопке (или к любому нижнему элементу)
    browser.execute_script("arguments[0].scrollIntoView(true);", submit_btn)

    robot_checkbox.click()
    robots_rule_radio.click()
    submit_btn.click()

    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()

finally:
    browser.quit()