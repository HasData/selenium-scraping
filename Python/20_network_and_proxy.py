import json

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# CDP example: block images/fonts ---
options = Options()
with webdriver.Chrome(options=options) as driver:
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": ["*.png", "*.jpg", "*.woff2"]})
    driver.get("https://example.com")

# Network monitoring: Chrome's performance log ---
# Selenium Wire is archived and no longer installs cleanly, the performance log
# reads the same traffic with plain Selenium.
options = Options()
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
with webdriver.Chrome(options=options) as driver:
    driver.get("https://example.com")
    for entry in driver.get_log("performance"):
        event = json.loads(entry["message"])["message"]
        if event["method"] == "Network.responseReceived":
            response = event["params"]["response"]
            print(response["url"], response["status"])

# Proxy example ---
# Chrome ignores credentials in --proxy-server. For a proxy with a login, run a
# local forwarder that adds them, or a small extension that answers the auth prompt.
options = Options()
options.add_argument("--proxy-server=http://127.0.0.1:8000")
with webdriver.Chrome(options=options) as driver:
    driver.get("https://example.com")
    print(driver.title)
