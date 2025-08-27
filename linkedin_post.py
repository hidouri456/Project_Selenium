"""
LinkedIn Post Example using Selenium with modern API patterns
This script demonstrates how to automate posting on LinkedIn using Selenium.
Note: LinkedIn frequently updates its UI and has anti-automation measures,
so this script may need adjustments based on the current state of LinkedIn's interface.
"""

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

def linkedin_login(driver, email, password):
    """
    Log in to LinkedIn with the provided credentials
    """
    # Navigate to LinkedIn login page
    driver.get("https://www.linkedin.com/login")
    
    # Wait for the login form to load
    try:
        # Find the email and password fields and login button
        email_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        
        # Enter credentials
        email_field.send_keys(email)
        password_field.send_keys(password)
        
        # Click login button
        login_button.click()
        
        # Wait for login to complete
        WebDriverWait(driver, 10).until(
            EC.url_contains("linkedin.com/feed")
        )
        print("Successfully logged in to LinkedIn  linkedin_postpy:47 - linkedin_post.py:47")
        return True
    
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Login failed: {str(e)} - linkedin_post.py:51")
        return False

def create_linkedin_post(driver, post_text):
    """
    Create a new post on LinkedIn with the provided text
    """
    try:
        # Wait for the feed page to load completely
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'share-box-feed-entry')]"))
        )
        
        # Click on the "Start a post" button
        start_post_button = driver.find_element(By.XPATH, "//button[contains(@class, 'share-box-feed-entry__trigger')]")
        start_post_button.click()
        
        # Wait for the post composer to appear
        post_composer = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'ql-editor')]"))
        )
        
        # Enter the post text
        post_composer.send_keys(post_text)
        
        # Wait a moment for the text to be entered
        time.sleep(2)
        
        # Click the Post button
        post_button = driver.find_element(By.XPATH, "//button[contains(@class, 'share-actions__primary-action')]")
        post_button.click()
        
        # Wait for the post to be published
        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((By.XPATH, "//button[contains(@class, 'share-actions__primary-action')]"))
        )
        
        print("Post successfully published on LinkedIn - linkedin_post.py:88")
        return True
    
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Failed to create post: {str(e)} - linkedin_post.py:92")
        return False

def main():
    # Set up Chrome options
    chrome_options = Options()
    
    # Optional: Add arguments to run Chrome in headless mode (no UI)
    # chrome_options.add_argument("--headless")
    
    # Optional: Disable notifications
    chrome_options.add_argument("--disable-notifications")
    
    # Optional: Set user data directory to maintain session
    # chrome_options.add_argument("--user-data-dir=./chrome-data")
    
    # Set up the WebDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Maximize window
    driver.maximize_window()
    
    try:
        # Replace with your LinkedIn credentials
        email = "your email@gmail.com"
        password = "your password "
        
        # Replace with your post text
        post_text = "Testing automated posting with Selenium! #automation #selenium #python"
        
        # Login to LinkedIn
        if linkedin_login(driver, email, password):
            # Create a post
            create_linkedin_post(driver, post_text)
            
            # Wait a moment to see the result
            time.sleep(5)
    
    except Exception as e:
        print(f"An error occurred: {str(e)} - linkedin_post.py:132")
    
    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    main()