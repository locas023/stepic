import os
import tempfile
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Chrome()
wait = WebDriverWait(browser, 10)

try:
    browser.get("http://suninjuly.github.io/file_input.html")

    # 1) Заполнить поля
    browser.find_element(By.NAME, "firstname").send_keys("Ivan")
    browser.find_element(By.NAME, "lastname").send_keys("Ivanov")
    browser.find_element(By.NAME, "email").send_keys("ivan@example.com")

    # 2) Создать .txt во временной папке (может быть пустым)
    tmp_dir = tempfile.gettempdir()
    file_path = os.path.join(tmp_dir, "selenium_empty.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("")

    # 3) Загрузить файл
    browser.find_element(By.ID, "file").send_keys(file_path)

    # 4) Submit
    browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()

finally:
    browser.quit()