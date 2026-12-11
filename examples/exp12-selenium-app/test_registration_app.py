"""Exercise 12 - Selenium tests for the containerized registration app.

Start the app first (Docker or Minikube), then run:
    APP_URL=http://localhost:5000 pytest -v test_registration_app.py
"""
import os

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

APP_URL = os.environ.get("APP_URL", "http://localhost:5000")


@pytest.fixture(scope="module")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()


def fill_form(driver, name, email, phone, event):
    driver.get(APP_URL)
    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "phone").send_keys(phone)
    if event:
        Select(driver.find_element(By.ID, "event")).select_by_visible_text(event)
    driver.find_element(By.ID, "submitBtn").click()
    msg = driver.find_element(By.ID, "message")
    WebDriverWait(driver, 5).until(lambda d: msg.text != "")   # wait for the fetch() reply
    return msg.text


def test_page_title(driver):
    driver.get(APP_URL)
    assert "TechFest 2026" in driver.title


def test_all_events_listed(driver):
    driver.get(APP_URL)
    options = [o.text for o in Select(driver.find_element(By.ID, "event")).options]
    assert options[1:] == ["Hackathon", "Paper Presentation", "Code Debugging", "Technical Quiz"]


def test_valid_registration(driver):
    text = fill_form(driver, "Rama", "rama@example.com", "9876543210", "Hackathon")
    assert text == "Thank you, Rama! You are registered for Hackathon."


def test_invalid_email(driver):
    text = fill_form(driver, "Rama", "rama@", "9876543210", "Hackathon")
    assert "Enter a valid email address." in text


def test_missing_event(driver):
    text = fill_form(driver, "Rama", "rama@example.com", "9876543210", None)
    assert "Please choose an event." in text


def test_health_endpoint(driver):
    driver.get(APP_URL + "/health")
    WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert '"status":"UP"' in driver.find_element(By.TAG_NAME, "body").text.replace(" ", "")
