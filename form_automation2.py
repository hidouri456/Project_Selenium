import csv
import os
import logging
from datetime import datetime # Already imported, good!
from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

# === Configuration ===
load_dotenv()
form_url = os.getenv("FORM_URL")

logging.basicConfig(filename='form_automation.log', level=logging.INFO, format='%(asctime)s - %(message)s')

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 20)

# === Charger CSV et préparer pour l'écriture ===
input_csv_path = 'data.csv'
output_csv_path = 'data_with_status_and_datetime.csv' 

# Lire le contenu existant et ajouter les nouvelles colonnes
with open(input_csv_path, newline='', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
   
    fieldnames = reader.fieldnames
    if 'status' not in fieldnames:
        fieldnames.append('status')
    if 'datetime' not in fieldnames: 
        fieldnames.append('datetime')

    rows_to_process = list(reader) 

with open(output_csv_path, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in rows_to_process:
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S') # Get current time
        row['datetime'] = current_time 

        try:
            driver.get(form_url)

            # === Étape 1 : Champs texte ===
            input_values = [row['last_name'], row['first_name'], row['age']]
            for i, value in enumerate(input_values):
                # IMPORTANT: Review and fix this XPath for age as per previous suggestions
                input_field = wait.until(EC.element_to_be_clickable((By.XPATH, f'(//input[@class="whsOnd zHQkBf"])[{i+1}]')))
                input_field.send_keys(value)

            # === Genre ===
            gender = row['gender'].strip().lower()
            if gender == 'male':
                wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@role="radio" and @data-value="Male"]'))).click()
            elif gender == 'female':
                wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@role="radio" and @data-value="Female"]'))).click()

            # === Occupation ===
            occupation = row['occupation'].strip().lower()
            if 'software engineer' in occupation:
                wait.until(EC.element_to_be_clickable((By.ID, "i33"))).click()
            elif 'mechanical engineer' in occupation:
                wait.until(EC.element_to_be_clickable((By.ID, "i36"))).click()
            else:
                wait.until(EC.element_to_be_clickable((By.ID, "i39"))).click()

            # === Suivant ===
            wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "l4V7wb"))).click()
            
            # === Étape 2 : Date de naissance ===
            wait.until(EC.element_to_be_clickable((By.XPATH, '//input[@type="date"]')))
            date_field = driver.find_element(By.CLASS_NAME,"whsOnd")
            date_field.send_keys(row['birth_date'])

            sleep(2) # Attendre un peu pour que la date soit bien prise en compte

            submit_button = wait.until(EC.element_to_be_clickable(( By.XPATH, '//div[@role="button"]//span[text()="إرسال"]')))
            submit_button.click()
            
            # === Vérification succès ===
          

            logging.info(f"✅ Soumission réussie pour {row.get('first_name')} {row.get('last_name')} - form_automation2.py:91")
            row['status'] = 'success' 

        except Exception as e:
            logging.error(f"❌ Échec pour {row.get('first_name', 'N/A')} {row.get('last_name', 'N/A')}: {str(e)} - form_automation2.py:95")
            row['status'] = 'error' 
        finally:
            writer.writerow(row) 

driver.quit()