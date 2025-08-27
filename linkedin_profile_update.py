"""
LinkedIn Profile Update Example using Selenium with modern API patterns
This script demonstrates how to automate updating different sections of a LinkedIn profile.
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
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException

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
        print("Successfully logged in to LinkedIn  linkedin_profile_updatepy:47 - linkedin_profile_update.py:47")
        return True
    
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Login failed: {str(e)} - linkedin_profile_update.py:51")
        return False

def navigate_to_profile(driver):
    """
    Navigate to the user's LinkedIn profile page using direct URL navigation
    """
    try:
        # Method 1: Navigate directly to /in/me (shortcut to your own profile)
        print("Navigating directly to profile using /in/me shortcut - linkedin_profile_update.py:60")
        driver.get("https://www.linkedin.com/in/me/")
        
        # Wait for profile page to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'pv-top-card') or contains(@class, 'profile-header')]"))
        )
        print("Successfully navigated to profile page - linkedin_profile_update.py:67")
        return True
        
    except (TimeoutException, NoSuchElementException) as e:
        print(f"Failed to navigate to profile using /in/me: {str(e)} - linkedin_profile_update.py:71")
        
        # Method 2: Try to find profile link in the navigation menu
        try:
            print("Attempting to find profile link in navigation menu - linkedin_profile_update.py:75")
            # Try to find any link that contains '/in/' which is typically a profile link
            profile_links = driver.find_elements(By.XPATH, "//a[contains(@href, '/in/')]")
            
            if profile_links:
                for link in profile_links:
                    href = link.get_attribute("href")
                    if href and "/in/" in href and not "/in/search" in href:
                        print(f"Found profile link: {href} - linkedin_profile_update.py:83")
                        driver.get(href)
                        
                        # Wait for profile page to load
                        WebDriverWait(driver, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'pv-top-card') or contains(@class, 'profile-header')]"))
                        )
                        print("Successfully navigated to profile page (found link method) - linkedin_profile_update.py:90")
                        return True
            
            # Method 3: Last resort - try to navigate to skills section directly
            print("Attempting to navigate directly to skills section - linkedin_profile_update.py:94")
            driver.get("https://www.linkedin.com/in/me/details/skills/")
            
            # Wait for skills section to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//section[contains(@class, 'skills') or contains(@id, 'skills')]"))
            )
            print("Successfully navigated directly to skills section - linkedin_profile_update.py:101")
            return True
                
        except (TimeoutException, NoSuchElementException) as e2:
            print(f"All navigation methods failed: {str(e2)} - linkedin_profile_update.py:105")
            return False

def update_about_section(driver, about_text):
    """
    Update the About section of the LinkedIn profile
    """
    try:
        # Scroll to the About section
        about_section = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//section[contains(@class, 'pv-about-section') or contains(@id, 'about-section')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView();", about_section)
        time.sleep(1)
        
        # Click the pencil/edit icon
        edit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//section[contains(@class, 'pv-about-section')]//button[contains(@aria-label, 'Edit') or contains(@class, 'artdeco-button')]"))
        )
        edit_button.click()
        
        # Wait for the edit form to appear
        about_textarea = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@role, 'textbox') or contains(@class, 'editor-content')]"))
        )
        
        # Clear existing text and enter new text
        driver.execute_script("arguments[0].innerHTML = '';", about_textarea)
        about_textarea.send_keys(about_text)
        
        # Click Save button
        save_button = driver.find_element(By.XPATH, "//button[contains(@class, 'artdeco-button--primary') or contains(text(), 'Save')]")
        save_button.click()
        
        # Wait for save to complete
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located((By.XPATH, "//button[contains(@class, 'artdeco-button--primary') and contains(text(), 'Save')]"))
        )
        
        print("Successfully updated About section - linkedin_profile_update.py:144")
        return True
        
    except (TimeoutException, NoSuchElementException, ElementClickInterceptedException) as e:
        print(f"Failed to update About section: {str(e)} - linkedin_profile_update.py:148")
        return False

def add_experience(driver, title, company, location, start_date, end_date=None, description=None):
    """
    Add a new experience entry to the LinkedIn profile
    """
    try:
        # Scroll to the Experience section
        experience_section = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//section[contains(@id, 'experience-section')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView();", experience_section)
        time.sleep(1)
        
        # Click the "+" button to add new experience
        add_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//section[contains(@id, 'experience-section')]//button[contains(@aria-label, 'Add') or contains(@class, 'artdeco-button')]"))
        )
        add_button.click()
        
        # Wait for the add experience form to appear
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//h2[contains(text(), 'Add experience')]"))
        )
        
        # Fill in the form fields
        # Title
        title_field = driver.find_element(By.ID, "title-typeahead")
        title_field.send_keys(title)
        
        # Company
        company_field = driver.find_element(By.ID, "company-typeahead")
        company_field.send_keys(company)
        
        # Location
        location_field = driver.find_element(By.ID, "location-typeahead")
        location_field.send_keys(location)
        
        # Start Date
        start_month_dropdown = driver.find_element(By.ID, "ember-select-list-month-start-date")
        start_month_dropdown.click()
        start_month_option = driver.find_element(By.XPATH, f"//div[@id='ember-select-list-month-start-date']//li[contains(text(), '{start_date.split()[0]}')]")
        start_month_option.click()
        
        start_year_field = driver.find_element(By.ID, "year-start-date")
        start_year_field.send_keys(start_date.split()[1])
        
        # End Date (if provided)
        if end_date:
            # Uncheck "I currently work here" if it's checked
            current_job_checkbox = driver.find_element(By.ID, "current-position-checkbox")
            if current_job_checkbox.is_selected():
                current_job_checkbox.click()
                
            end_month_dropdown = driver.find_element(By.ID, "ember-select-list-month-end-date")
            end_month_dropdown.click()
            end_month_option = driver.find_element(By.XPATH, f"//div[@id='ember-select-list-month-end-date']//li[contains(text(), '{end_date.split()[0]}')]")
            end_month_option.click()
            
            end_year_field = driver.find_element(By.ID, "year-end-date")
            end_year_field.send_keys(end_date.split()[1])
        else:
            # Check "I currently work here"
            current_job_checkbox = driver.find_element(By.ID, "current-position-checkbox")
            if not current_job_checkbox.is_selected():
                current_job_checkbox.click()
        
        # Description (if provided)
        if description:
            description_field = driver.find_element(By.XPATH, "//div[contains(@role, 'textbox') or contains(@class, 'editor-content')]")
            description_field.send_keys(description)
        
        # Click Save button
        save_button = driver.find_element(By.XPATH, "//button[contains(@class, 'artdeco-button--primary') or contains(text(), 'Save')]")
        save_button.click()
        
        # Wait for save to complete
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located((By.XPATH, "//h2[contains(text(), 'Add experience')]"))
        )
        
        print("Successfully added new experience - linkedin_profile_update.py:230")
        return True
        
    except (TimeoutException, NoSuchElementException, ElementClickInterceptedException) as e:
        print(f"Failed to add experience: {str(e)} - linkedin_profile_update.py:234")
        return False

def add_skill(driver, skill_name):
    """
    Add a new skill to the LinkedIn profile - Enhanced version with more robust element detection
    """
    try:
        # Force navigation to the skills section using the direct URL
        print("Navigating directly to skills section - linkedin_profile_update.py:243")
        driver.get("https://www.linkedin.com/in/me/details/skills/")
        
        # Add a longer wait to ensure the page is fully loaded
        print("Waiting for skills page to load completely - linkedin_profile_update.py:247")
        time.sleep(5)
        
        # Take a screenshot for debugging
        driver.save_screenshot("skills_page.png")
        print("Saved screenshot of skills page to skills_page.png - linkedin_profile_update.py:252")
        
        # Try multiple approaches to find and click the add button
        print("Trying multiple approaches to find the add button - linkedin_profile_update.py:255")
        
        # Approach 1: Look for any button with "Add" text or aria-label
        print("Approach 1: Looking for buttons with 'Add' text or arialabel - linkedin_profile_update.py:258")
        add_buttons = driver.find_elements(By.XPATH, "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add')]")
        
        # Print all found buttons for debugging
        print(f"Found {len(add_buttons)} potential add buttons - linkedin_profile_update.py:262")
        for i, button in enumerate(add_buttons):
            try:
                button_text = button.text
                button_aria = button.get_attribute("aria-label") or ""
                button_class = button.get_attribute("class") or ""
                print(f"Button {i}: Text='{button_text}', Arialabel='{button_aria}', Class='{button_class}' - linkedin_profile_update.py:268")
            except:
                print(f"Button {i}: Could not get attributes - linkedin_profile_update.py:270")
        
        # Try to click the first visible and enabled button
        add_button_clicked = False
        for button in add_buttons:
            try:
                if button.is_displayed() and button.is_enabled():
                    # Scroll to the button to make sure it's in view
                    driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(1)
                    
                    # Click the button
                    print(f"Clicking button: {button.text or button.get_attribute('arialabel')} - linkedin_profile_update.py:282")
                    button.click()
                    add_button_clicked = True
                    time.sleep(2)
                    break
            except Exception as e:
                print(f"Error clicking button: {str(e)} - linkedin_profile_update.py:288")
                continue
        
        # Approach 2: If no button was clicked, try a more generic approach
        if not add_button_clicked:
            print("Approach 2: Using JavaScript to click any add button - linkedin_profile_update.py:293")
            try:
                # Try to use JavaScript to click any button that might be an add button
                driver.execute_script("""
                    var buttons = document.querySelectorAll('button');
                    for (var i = 0; i < buttons.length; i++) {
                        var button = buttons[i];
                        if (button.innerText.toLowerCase().includes('add') ||
                            (button.getAttribute('aria-label') && button.getAttribute('aria-label').toLowerCase().includes('add'))) {
                            button.click();
                            return true;
                        }
                    }
                    return false;
                """)
                time.sleep(2)
                add_button_clicked = True
            except Exception as e:
                print(f"Error using JavaScript to click add button: {str(e)} - linkedin_profile_update.py:311")
        
        # Approach 3: Try to use the "Add a new skill" link if it exists
        if not add_button_clicked:
            print("Approach 3: Looking for 'Add a new skill' link - linkedin_profile_update.py:315")
            try:
                add_links = driver.find_elements(By.XPATH, "//a[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add') and contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'skill')]")
                if add_links:
                    add_links[0].click()
                    time.sleep(2)
                    add_button_clicked = True
            except Exception as e:
                print(f"Error clicking 'Add a new skill' link: {str(e)} - linkedin_profile_update.py:323")
        
        # Take a screenshot after clicking the add button
        driver.save_screenshot("after_add_button.png")
        print("Saved screenshot after clicking add button to after_add_button.png - linkedin_profile_update.py:327")
        
        # If we couldn't click any add button, return failure
        if not add_button_clicked:
            print("Could not find or click any add button - linkedin_profile_update.py:331")
            return False
        
        # Look for the skill input field with multiple approaches
        print("Looking for skill input field - linkedin_profile_update.py:335")
        
        # Approach 1: Look for input fields with skill-related attributes
        input_fields = driver.find_elements(By.XPATH, "//input[contains(@id, 'skill') or contains(@name, 'skill') or contains(@placeholder, 'skill') or contains(@aria-label, 'skill')]")
        
        # Approach 2: If no skill-specific input found, look for any text input in a dialog
        if not input_fields:
            print("Approach 2: Looking for any text input in a dialog - linkedin_profile_update.py:342")
            input_fields = driver.find_elements(By.XPATH, "//div[contains(@role, 'dialog')]//input[@type='text']")
        
        # Approach 3: If still no input found, look for any text input
        if not input_fields:
            print("Approach 3: Looking for any text input - linkedin_profile_update.py:347")
            input_fields = driver.find_elements(By.XPATH, "//input[@type='text']")
        
        # Print all found input fields for debugging
        print(f"Found {len(input_fields)} potential input fields - linkedin_profile_update.py:351")
        for i, field in enumerate(input_fields):
            try:
                field_id = field.get_attribute("id") or ""
                field_name = field.get_attribute("name") or ""
                field_placeholder = field.get_attribute("placeholder") or ""
                field_aria = field.get_attribute("aria-label") or ""
                print(f"Input {i}: ID='{field_id}', Name='{field_name}', Placeholder='{field_placeholder}', Aria-label='{field_aria}' - linkedin_profile_update.py:358")
            except:
                print(f"Input {i}: Could not get attributes - linkedin_profile_update.py:360")
        
        if input_fields:
            # Use the first input field found
            skill_field = input_fields[0]
            
            # Scroll to the input field to make sure it's in view
            driver.execute_script("arguments[0].scrollIntoView(true);", skill_field)
            time.sleep(1)
            
            # Clear and enter the skill name
            print(f"Entering skill name: {skill_name} - linkedin_profile_update.py:371")
            skill_field.clear()
            skill_field.send_keys(skill_name)
            time.sleep(2)
            
            # Take a screenshot after entering the skill name
            driver.save_screenshot("after_entering_skill.png")
            print("Saved screenshot after entering skill to after_entering_skill.png - linkedin_profile_update.py:378")
            
            # Try to find and click on a suggestion
            suggestion_clicked = False
            try:
                print("Looking for skill suggestions - linkedin_profile_update.py:383")
                
                # Wait for suggestions to appear
                time.sleep(2)
                
                # Approach 1: Look for list items in a dropdown
                suggestions = driver.find_elements(By.XPATH, "//li[contains(@class, 'search-result') or contains(@id, 'suggestion') or contains(@role, 'option')]")
                
                # Approach 2: If no suggestions found, look for any clickable element in a dropdown
                if not suggestions:
                    print("Approach 2: Looking for any clickable element in a dropdown - linkedin_profile_update.py:393")
                    suggestions = driver.find_elements(By.XPATH, "//div[contains(@class, 'dropdown') or contains(@class, 'typeahead')]//div[@role='button' or @role='option']")
                
                # Print all found suggestions for debugging
                print(f"Found {len(suggestions)} potential suggestions - linkedin_profile_update.py:397")
                for i, suggestion in enumerate(suggestions):
                    try:
                        suggestion_text = suggestion.text
                        suggestion_class = suggestion.get_attribute("class") or ""
                        print(f"Suggestion {i}: Text='{suggestion_text}', Class='{suggestion_class}' - linkedin_profile_update.py:402")
                    except:
                        print(f"Suggestion {i}: Could not get attributes - linkedin_profile_update.py:404")
                
                if suggestions:
                    # Click the first suggestion
                    print(f"Clicking suggestion: {suggestions[0].text} - linkedin_profile_update.py:408")
                    suggestions[0].click()
                    suggestion_clicked = True
                    time.sleep(2)
                else:
                    # If no suggestions found, just continue with the text entered
                    print(f"No suggestions found for skill: {skill_name}, continuing with text as entered - linkedin_profile_update.py:414")
                    # Press Enter to submit
                    skill_field.send_keys(Keys.RETURN)
                    time.sleep(2)
            except Exception as e:
                print(f"Error handling suggestions: {str(e)}, continuing - linkedin_profile_update.py:419")
                # Press Enter to submit
                skill_field.send_keys(Keys.RETURN)
                time.sleep(2)
            
            # Take a screenshot after selecting a suggestion
            driver.save_screenshot("after_suggestion.png")
            print("Saved screenshot after suggestion to after_suggestion.png - linkedin_profile_update.py:426")
            
            # Look for the Add/Save button with multiple approaches
            print("Looking for save/add button - linkedin_profile_update.py:429")
            
            # Approach 1: Look for primary buttons with Add or Save text
            save_buttons = driver.find_elements(By.XPATH, "//button[contains(@class, 'artdeco-button--primary') or contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add') or contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'save')]")
            
            # Print all found save buttons for debugging
            print(f"Found {len(save_buttons)} potential save buttons - linkedin_profile_update.py:435")
            for i, button in enumerate(save_buttons):
                try:
                    button_text = button.text
                    button_class = button.get_attribute("class") or ""
                    print(f"Save Button {i}: Text='{button_text}', Class='{button_class}' - linkedin_profile_update.py:440")
                except:
                    print(f"Save Button {i}: Could not get attributes - linkedin_profile_update.py:442")
            
            # Try to click the first visible and enabled save button
            save_button_clicked = False
            for button in save_buttons:
                try:
                    if button.is_displayed() and button.is_enabled():
                        # Scroll to the button to make sure it's in view
                        driver.execute_script("arguments[0].scrollIntoView(true);", button)
                        time.sleep(1)
                        
                        # Click the button
                        print(f"Clicking save button: {button.text} - linkedin_profile_update.py:454")
                        button.click()
                        save_button_clicked = True
                        time.sleep(3)
                        break
                except Exception as e:
                    print(f"Error clicking save button: {str(e)} - linkedin_profile_update.py:460")
                    continue
            
            # Approach 2: If no save button was clicked, try a more generic approach
            if not save_button_clicked:
                print("Approach 2: Using JavaScript to click any save/add button - linkedin_profile_update.py:465")
                try:
                    # Try to use JavaScript to click any button that might be a save button
                    driver.execute_script("""
                        var buttons = document.querySelectorAll('button');
                        for (var i = 0; i < buttons.length; i++) {
                            var button = buttons[i];
                            var text = button.innerText.toLowerCase();
                            if (text.includes('add') || text.includes('save')) {
                                button.click();
                                return true;
                            }
                        }
                        return false;
                    """)
                    time.sleep(3)
                    save_button_clicked = True
                except Exception as e:
                    print(f"Error using JavaScript to click save button: {str(e)} - linkedin_profile_update.py:483")
            
            # Take a final screenshot
            driver.save_screenshot("after_save.png")
            print("Saved final screenshot to after_save.png - linkedin_profile_update.py:487")
            
            # Check if we were able to click a save button
            if save_button_clicked or suggestion_clicked:
                print(f"Successfully added skill: {skill_name} - linkedin_profile_update.py:491")
                return True
            else:
                print("Could not find or click any save button - linkedin_profile_update.py:494")
                return False
        else:
            print("Could not find any input field - linkedin_profile_update.py:497")
            return False
        
    except Exception as e:
        print(f"Failed to add skill: {str(e)} - linkedin_profile_update.py:501")
        # Take an error screenshot
        try:
            driver.save_screenshot("error_screenshot.png")
            print("Saved error screenshot to error_screenshot.png - linkedin_profile_update.py:505")
        except:
            pass
        return False

def main():
    """
    Main function to run the LinkedIn profile update script
    """
    print("\n" + "="*80)
    print("LINKEDIN PROFILE UPDATE SCRIPT - ENHANCED VERSION")
    print("="*80)
    
    # Check if the user has replaced the default credentials
    email = "your address email "  # ⚠️ IMPORTANT: Replace with your actual LinkedIn email
    password = "your Password"        # ⚠️ IMPORTANT: Replace with your actual LinkedIn password
    
    if email == "your_email@example.com" or password == "your_password":
        print("\n⚠️  WARNING: You need to replace the default credentials with your actual LinkedIn credentials!")
        print("Please edit this file and replace the following lines in the main() function:")
        print('    email = "your_email@example.com"  # Replace with your actual LinkedIn email')
        print('    password = "your_password"        # Replace with your actual LinkedIn password')
        print("\nExiting script. Please update your credentials and run again.")
        return
    
    print("\n📋 Starting LinkedIn profile update process...")
    print(f"👤 Using account: {email}")
    
    # Set up Chrome options
    chrome_options = Options()
    
    # Disable notifications
    chrome_options.add_argument("--disable-notifications")
    
    # Add user agent to make the browser look more like a real user
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36")
    
    # Disable automation flags
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    
    print("\n🌐 Setting up Chrome browser...")
    
    # Set up the WebDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Maximize window
    driver.maximize_window()
    
    try:
        print("\n🔑 Logging in to LinkedIn...")
        # Login to LinkedIn
        if linkedin_login(driver, email, password):
            print("\n👤 Successfully logged in. Navigating to profile...")
            
            # Navigate to profile
            if navigate_to_profile(driver):
                print("\n➕ Adding 'Selenium' skill to your profile...")
                
                # Add the Selenium skill
                if add_skill(driver, "Selenium"):
                    print("\n✅ Successfully added 'Selenium' skill to your profile!")
                    print("   Check the screenshots saved in the current directory to verify.")
                else:
                    print("\n❌ Failed to add 'Selenium' skill to your profile.")
                    print("   Please check the screenshots saved in the current directory for debugging.")
            else:
                print("\n❌ Failed to navigate to your profile.")
        else:
            print("\n❌ Failed to log in to LinkedIn. Please check your credentials.")
    
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        # Take a screenshot of the error state
        try:
            driver.save_screenshot("error_state.png")
            print("   Screenshot of error state saved to error_state.png")
        except:
            pass
    
    finally:
        print("\n🔚 Finishing up...")
        # Wait a moment to see the results
        time.sleep(5)
        
        # Close the browser
        driver.quit()
        
        print("\n📝 Process completed. Check the console output and screenshots for results.")
        print("   If the skill was not added successfully, try running the script again")
        print("   or manually add the skill through the LinkedIn website.")
        print("\n" + "="*80)

if __name__ == "__main__":
    main()
