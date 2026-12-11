"""Exercise 10 - first Selenium script: open a page and read it."""
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")          # remove this line to watch the browser

driver = webdriver.Chrome(options=options)      # Selenium Manager finds/downloads the driver
try:
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    print("Title :", driver.title)

    text_box = driver.find_element(By.NAME, "my-text")
    text_box.send_keys("Rama")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    message = driver.find_element(By.ID, "message").text
    print("Result:", message)
    assert message == "Received!"
    print("Test passed")
finally:
    driver.quit()
