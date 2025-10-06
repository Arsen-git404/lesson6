from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("http://uitestingplayground.com/textinput")

    wait = WebDriverWait(driver, 10)

    input_box = wait.until(EC.presence_of_element_located((By.ID, "newButtonName")))
    input_box.send_keys("SkyPro")

    button = wait.until(EC.element_to_be_clickable((By.ID, "updatingButton")))
    button.click()


    wait.until(lambda d: d.find_element(By.ID, "updatingButton").text.strip() == "SkyPro")

    updated_text = driver.find_element(By.ID, "updatingButton").text.strip()
    print(updated_text)

finally:
    driver.quit()