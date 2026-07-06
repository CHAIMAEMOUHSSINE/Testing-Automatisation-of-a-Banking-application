from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Create a Chrome browser
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Maximize the browser window
driver.maximize_window()

# Open the website
driver.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=0F2378B6D074A1DABDA1796C14DE40C9")
# Print the page title
print(driver.title)

# Close the browser
driver.quit()