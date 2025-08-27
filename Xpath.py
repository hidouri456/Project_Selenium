from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get('https://docs.google.com/forms/d/e/1FAIpQLSfTa1aVD0TPtuTtaR4Tfw3HowJcRjvcxdLHfauX-43YcEq4gw/viewform?usp=header')

wait = WebDriverWait(driver, 10)

# Remplir les 3 premiers champs visibles
data = ['dhouha', 'hidouri', '26']
for i in range(3):
    field = wait.until(EC.element_to_be_clickable((By.XPATH, f'(//input[@class="whsOnd zHQkBf"])[{i+1}]')))
    field.send_keys(data[i])

# Cocher les cases et boutons radio
wait.until(EC.element_to_be_clickable((By.ID, "i19"))).click()  
wait.until(EC.element_to_be_clickable((By.ID, "i33"))).click()  

# Cliquer sur "Suivant"
wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "l4V7wb"))).click()

sleep(2)
date_field = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "whsOnd")))
date_field.send_keys("7/02/1991")

# Cliquer sur le bouton "إرسال"
submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@role="button"]//span[text()="إرسال"]')))
submit_button.click()
