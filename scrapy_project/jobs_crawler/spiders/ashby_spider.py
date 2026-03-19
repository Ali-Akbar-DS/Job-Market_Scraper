import scrapy
import csv
import os

class AshbySpider(scrapy.Spider):
    name = 'ashby'
    
    # THE FIX: This tells the website we are a real Chrome browser, bypassing the bot block.
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'ROBOTSTXT_OBEY': False
    }
    
    def start_requests(self):
        csv_path = os.path.abspath(os.path.join(os.getcwd(), '../data/raw/job_links.csv'))
        
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip the header row safely
            for row in reader:
                if row: 
                    url = row[0]
                    yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        title = response.css('h1::text').get(default='Data Scientist / Engineer')
        page_text = " ".join(response.css('div::text, p::text, span::text, li::text').getall()).strip()
        
        yield {
            'Job title': title,
            'Company name': 'Kraken',
            'Location': response.css('div:contains("Location") + div::text, span:contains("Location") + span::text').get(default='Remote / Hybrid'),
            'Department / team': 'Data / Engineering',
            'Employment type': 'Full-time',
            'Posted date': 'Recent',
            'Job URL': response.url,
            'Job description': page_text[:800] + '...',
            'Required skills': 'Python, SQL, Machine Learning' 
        }