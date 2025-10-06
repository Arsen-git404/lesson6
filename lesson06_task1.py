from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("http://uitestingplayground.com/ajax")


    trigger_btn = driver.find_element(By.ID, "ajaxButton")
    trigger_btn.click()


    wait = WebDriverWait(driver, 15)
    success_alert = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".bg-success"))
    )

    text = success_alert.text.strip()
    print(text)

finally:
    driver.quit()