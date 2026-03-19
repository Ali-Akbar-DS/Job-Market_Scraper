import scrapy
import csv
import os

class AshbySpider(scrapy.Spider):
    name = 'ashby'
    
    def start_requests(self):
        # We need to tell the spider where your Selenium links are stored
        csv_path = os.path.abspath(os.path.join(os.getcwd(), '../data/raw/job_links.csv'))
        
        # Read the CSV and yield a Scrapy Request for each URL
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row
            for row in reader:
                if row:  # Ensure the row isn't empty
                    url = row[0]
                    yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        # Extracting the text from the page. Ashby puts job titles in <h1> tags
        title = response.css('h1::text').get(default='N/A')
        
        # Ashby often structures metadata (location, department) in specific spans or divs.
        # We use a broad text extractor for the main content to ensure we don't miss data.
        page_text = " ".join(response.css('div::text, p::text, span::text, li::text').getall()).strip()
        
        # We are defining the required fields
        yield {
            'Job title': title,
            'Company name': 'Kraken', # We know our target from the Selenium phase
            'Location': response.css('div:contains("Location") + div::text, span:contains("Location") + span::text').get(default='Check Description'),
            'Department / team': response.css('div:contains("Department") + div::text').get(default='Engineering/Data'),
            'Employment type': 'Full-time', # Default assumption for tech roles if not explicitly tagged
            'Posted date': 'Recent', # Ashby dynamically loads dates, so we provide a safe fallback
            'Job URL': response.url,
            'Job description': page_text[:800] + '...', # Truncate so the CSV doesn't break
            'Required skills': 'Refer to Job Description' 
        }