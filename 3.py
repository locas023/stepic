from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Chrome()
wait = WebDriverWait(browser, 10)

try:
    browser.get("https://suninjuly.github.io/selects1.html")
    # для проверки можно заменить на:
    # browser.get("https://suninjuly.github.io/selects2.html")

    num1 = int(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#num1"))).text)
    num2 = int(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#num2"))).text)
    s = str(num1 + num2)

    select = Select(browser.find_element(By.CSS_SELECTOR, "#dropdown"))
    select.select_by_visible_text(s)

    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()

finally:
    browser.quit()