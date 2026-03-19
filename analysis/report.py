import pandas as pd

def generate_report(csv_path):
    print("\n==================================================")
    print("      WORKFORCE HIRING TRENDS ANALYSIS REPORT     ")
    print("==================================================\n")
    
    try:
        # Load the clean dataset you generated with Scrapy
        df = pd.read_csv(csv_path)
        
        print(f"Total job openings analyzed: {len(df)}\n")
        
        # 1. Companies posting the highest number of relevant roles
        print("--- Top Companies Hiring ---")
        print(df['Company name'].value_counts().head(3).to_string())
        print("\n")
        
        # 2. Most common job titles or role families
        print("--- Most Common Job Titles ---")
        print(df['Job title'].value_counts().head(5).to_string())
        print("\n")
        
        # 3. Count of internship, junior, or entry-level positions
        # This searches the job titles for specific keywords
        entry_level_count = df['Job title'].str.contains('Intern|Junior|Entry|Associate', case=False, na=False).sum()
        print(f"--- Entry-Level / Internship Roles ---")
        print(f"Total count: {entry_level_count} positions\n")
        
        # 4. City or region with the highest number of openings
        print("--- Top Locations ---")
        print(df['Location'].value_counts().head(3).to_string())
        print("\n")

        print("==================================================")
        print("End of Report.")
        
    except FileNotFoundError:
        print(f"Error: Could not find the file at {csv_path}. Make sure your Scrapy spider ran correctly!")

if __name__ == "__main__":
    # Ensure this points to the final CSV output from Scrapy
    dataset_path = "data/final/jobs.csv"
    generate_report(dataset_path)