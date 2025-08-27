# Selenium Script Update Plan

## Problem Analysis

The error in `example.py` is occurring because the script is using outdated Selenium API methods. The specific issues are:

1. The Chrome WebDriver initialization method has changed in newer Selenium versions
2. The element finding method `find_element_by_name` is deprecated

## Required Changes

### 1. Update Imports

Add the following imports to the script:

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
```

### 2. Update WebDriver Initialization

Replace:
```python
driver = webdriver.Chrome('./chromedriver')
```

With:
```python
chrome_options = Options()
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
```

This approach uses `webdriver_manager` to automatically download and manage the appropriate chromedriver version for your system.

### 3. Update Element Finding Method

Replace:
```python
search_bar = driver.find_element_by_name("q")
```

With:
```python
search_bar = driver.find_element(By.NAME, "q")
```

## Complete Updated Script

```python
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

# Set up Chrome options
chrome_options = Options()
# Add any options if needed

# Create a new instance of the Chrome driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

# Open the Python website
driver.get("https://www.python.org")

# Print the page title
print(driver.title)

# Find the search bar using its name attribute
search_bar = driver.find_element(By.NAME, "q")
search_bar.clear()
search_bar.send_keys("getting started with python")
search_bar.send_keys(Keys.RETURN)

# Print the current URL
print(driver.current_url)

# Close the browser window
driver.close()
```

## Implementation Steps

1. Install webdriver_manager if not already installed:
   ```
   pip install webdriver-manager
   ```

2. Update the script with the changes outlined above

3. Run the updated script to verify it works correctly

## Additional Notes

- The `webdriver_manager` package simplifies the process of managing browser drivers by automatically downloading and setting up the appropriate driver for your browser version.
- The new element finding methods using `By` class are more explicit and maintainable.
- If you need the browser window to stay open after the script finishes, you can add the `detach` option as shown in `sel1.py`:
  ```python
  chrome_options.add_experimental_option("detach", True)