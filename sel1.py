from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.youtube.com")
driver.maximize_window()

search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("never gonna give you up")
search_box.send_keys(Keys.RETURN)

wait = WebDriverWait(driver, 10)
first_video_link = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a#video-title')))
first_video_link.click()

# import time
# time.sleep(5)  # Wait for 5 seconds
# driver.quit()
