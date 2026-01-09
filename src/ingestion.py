import requests
from bs4 import BeautifulSoup
import re
from pypdf import PdfReader # <-- Import this

class DataIngestion:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def clean_text(self, text):
        """Cleans text by removing extra whitespaces and citations."""
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\[\d+\]', '', text)
        return text.strip()

    def scrape_url(self, url):
        """Scrapes text from a URL."""
        print(f"🌐 Scraping data from URL: {url}...")
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code != 200:
                return ""
            soup = BeautifulSoup(response.text, 'html.parser')
            paragraphs = soup.find_all('p')
            return self.clean_text(" ".join([p.get_text() for p in paragraphs]))
        except Exception as e:
            print(f"❌ Error scraping URL: {e}")
            return ""

    # --- NEW FUNCTION FOR PDF ---
    def load_pdf(self, file_path):
        """Extracts text from a local PDF file."""
        print(f"📄 Extracting text from PDF: {file_path}...")
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + " "
            
            cleaned = self.clean_text(text)
            print(f"✅ Successfully extracted {len(cleaned)} characters from PDF.")
            return cleaned
        except Exception as e:
            print(f"❌ Error reading PDF: {e}")
            return ""