from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


REPO_URL = "https://github.com/irisdj/MyFirstSeleniumQA"
EXPECTED_TITLE_PART = "irisdj/MyFirstSeleniumQA"


try:
    # 1. Initialize Driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    print("Browser session initialized.")

    # 2. Navigate Directly to Your Repository
    driver.get(REPO_URL)
    print(f"Navigated to {REPO_URL}")
    time.sleep(3)  # Wait for the page to load

    # 3. Verification 1: Check the Page Title
    actual_title = driver.title
    if EXPECTED_TITLE_PART in actual_title:
        print(
            f"\nThe test passed! (Title): The page title contains '{EXPECTED_TITLE_PART}'.")
    else:
        print(
            f"\nThe test failed! (Title): Expected '{EXPECTED_TITLE_PART}' not found in title: {actual_title}")

    # 4. Verification 2: Check for a Key Element
    # We will verify the main repository header element is present.
    # The XPath targets the repository name displayed on the page.
    repo_header_xpath = "//a[@data-pjax='#repo-content-pjax-container']/strong[text()='MyFirstSeleniumQA']"
    repo_header = driver.find_element(By.XPATH, repo_header_xpath)

    if repo_header.is_displayed():
        print("Test passed! (Element): The repository name header is visible on the page.")
    else:
        print("Test failed! (Element): The repository name header was not visible.")

except Exception as e:
    print(f"\nAn error occurred during execution: {e}")

finally:
    # 5. Teardown
    if 'driver' in locals() or 'driver' in globals():
        driver.quit()
        print("Browser closed.")
