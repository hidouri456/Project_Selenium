from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options



# Set up Chrome options
chrome_options = Options()
# Add any options if needed

# Set up the WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)




# Open a website with a dropdown (example URL)

driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")




# Switch to the iframe containing the dropdown

driver.switch_to.frame("iframeResult")




# Locate the dropdown element

dropdown_element = driver.find_element(By.ID, "cars")




# Create a Select object

dropdown = Select(dropdown_element)




# Select an option by visible text

dropdown.select_by_visible_text("Volvo")




# Select an option by value

dropdown.select_by_value("saab")




# Select an option by index (starting at 0)

dropdown.select_by_index(2)




# Close the browser

driver.quit()