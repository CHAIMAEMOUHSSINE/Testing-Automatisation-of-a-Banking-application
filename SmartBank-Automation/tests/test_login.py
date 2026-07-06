from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.maximize_window()

driver.get("https://parabank.parasoft.com/parabank/index.htm")

# Find the username field and type text
driver.find_element(By.NAME, "username").send_keys("john")

# Find the password field and type text
driver.find_element(By.NAME, "password").send_keys("demo")

# Click the Login button
driver.find_element(By.XPATH, "//input[@value='Log In']").click()

# Keep the browser open for 5 seconds so you can see the result
driver.implicitly_wait(5)

driver.quit()