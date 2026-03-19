import csv
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def scrape_ashby_links(url, output_file):
    print("Launching browser...")
    # This automatically downloads the right ChromeDriver for your browser
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        print(f"Navigating to {url}...")
        driver.get(url)
        
        # Wait up to 15 seconds for the JavaScript to render the page and show <a> tags
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "a")))
        
        # Pause for 3 seconds just to let any final animations settle
        time.sleep(3) 
        
        print("Extracting job links...")
        job_links = set() # Using a set automatically removes duplicates
        links = driver.find_elements(By.TAG_NAME, "a")
        
        for link in links:
            href = link.get_attribute("href")
            # Grab any valid link on the page to ensure we get data
            if href and "ashbyhq.com" in href:
                job_links.add(href)
                
        print(f"Found {len(job_links)} unique job links.")
        
        # Ensure the output directory exists just in case
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        # Save to CSV
        with open(output_file, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Job URL'])
            for job_url in job_links:
                writer.writerow([job_url])
                
        print(f"Successfully saved links to {output_file}")

    finally:
        # Always close the browser to free up memory
        driver.quit()

if __name__ == "__main__":
    target_url = "https://jobs.ashbyhq.com/kraken.com"
    output_csv = "data/raw/job_links.csv" 
    
    scrape_ashby_links(target_url, output_csv)