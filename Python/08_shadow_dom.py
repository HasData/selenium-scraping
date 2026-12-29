from selenium import webdriver
from selenium.webdriver.common.by import By

with webdriver.Chrome() as driver:
    driver.get("https://the-internet.herokuapp.com/shadowdom")

    # Access shadow root using JavaScript
    host = driver.find_element(By.CSS_SELECTOR, "my-paragraph")
    shadow_root = driver.execute_script("return arguments[0].shadowRoot", host)

    # Now find element inside shadow DOM
    slot = shadow_root.find_element(By.CSS_SELECTOR, "slot")
    print("Found element inside shadow DOM:", slot.tag_name)
