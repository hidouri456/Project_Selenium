

import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def facebook_login(driver, email, password):
    """
    Log in to Facebook with the provided credentials
    """
   
    driver.get("https://www.facebook.com/")
    
    
    try:
        cookie_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Allow') or contains(text(), 'Accept')]"))
        )
        cookie_button.click()
        print("Accepted cookies - facebook_post.py:28")
    except (TimeoutException, NoSuchElementException):
        print("No cookie dialog found or already accepted - facebook_post.py:30")
    
   
    try:
        
        email_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        password_field = driver.find_element(By.ID, "pass")
        login_button = driver.find_element(By.NAME, "login")
        
      
        email_field.send_keys(email)
        password_field.send_keys(password)
        
       
        login_button.click()
        
     
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='main']"))
        )
        print("Successfully logged in to Facebook - facebook_post.py:52")
        return True
    
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Login failed: {str(e)} - facebook_post.py:56")
        return False

def create_facebook_post(driver, post_text):
    """
    Create a new post on Facebook with the provided text
    """
    try:
       
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='main']"))
        )
        
        
        create_post_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and contains(text(), \"What's on your mind\") or contains(@aria-label, 'Create')]"))
        )
        create_post_button.click()
        
        
        post_composer = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[@contenteditable='true' or @role='textbox']"))
        )
        
        
        post_composer.send_keys(post_text)
        
        
        time.sleep(2)
        
    
        post_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='dialog']//div[@aria-label='Post' or text()='Post']"))
        )
        post_button.click()
        
      
        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((By.XPATH, "//div[@role='dialog']"))
        )
        
        print("Post successfully published on Facebook - facebook_post.py:97")
        return True
    
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Failed to create post: {str(e)} - facebook_post.py:101")
        return False

def main():
    
    chrome_options = Options()
  
    chrome_options.add_argument("--disable-notifications")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
 
    driver.maximize_window()
    
    try:
        
        email = "your_email@example.com"
        password = "your_password"
        
       
        post_text = "Testing automated posting with Selenium! #automation #selenium #python"
        
        
        if facebook_login(driver, email, password):
           
            create_facebook_post(driver, post_text)
            
           
            time.sleep(5)
    
    except Exception as e:
        print(f"An error occurred: {str(e)} - facebook_post.py:132")
    
    finally:
       
        driver.quit()

if __name__ == "__main__":
    main()