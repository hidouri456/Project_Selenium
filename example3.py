from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


# Set up Chrome options
chrome_options = Options()
# Add any options if needed

# Set up the WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)



# Open a website that has an alert button (using a demo site)

driver.get("https://demoqa.com/alerts")


# Click a button that triggers an alert
# This site has a button with ID 'alertButton' that will trigger a simple alert

trigger_alert_button = driver.find_element(By.ID, "alertButton")
trigger_alert_button.click()




# Switch to the alert and accept it

alert = driver.switch_to.alert

print("Alert text: - example3.py:37", alert.text)

alert.accept()



# Close the browser

driver.quit()