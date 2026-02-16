import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin, urlparse
import time

class WebCrawler:
    """
    Web crawler to fetch live data from Binghalib company websites
    when JSON data is insufficient
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session = requests.Session()
    
    def crawl_website(self, url, max_depth=2):
        """
        Crawl a website and extract text content
        
        Args:
            url: Website URL to crawl
            max_depth: Maximum depth of pages to crawl
            
        Returns:
            Dictionary with extracted content
        """
        try:
            response = self.session.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer"]):
                script.decompose()
            
            # Extract text
            text = soup.get_text()
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            # Extract metadata
            title = soup.find('title')
            title_text = title.get_text() if title else ""
            
            meta_description = soup.find('meta', attrs={'name': 'description'})
            description = meta_description['content'] if meta_description else ""
            
            # Extract contact information
            emails = self._extract_emails(text)
            phones = self._extract_phones(text)
            
            return {
                'url': url,
                'title': title_text,
                'description': description,
                'content': text[:5000],  # Limit content
                'emails': list(emails),
                'phones': list(phones)
            }
        
        except Exception as e:
            print(f"Error crawling {url}: {e}")
            return None
    
    def _extract_emails(self, text):
        """Extract email addresses from text"""
        import re
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return set(re.findall(email_pattern, text))
    
    def _extract_phones(self, text):
        """Extract phone numbers from text"""
        import re
        phone_pattern = r'\+?\d{1,4}[-.\s]?\(?\d{1,3}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,4}[-.\s]?\d{1,9}'
        return set(re.findall(phone_pattern, text))
    
    def search_web(self, query):
        """
        Search the web for information (fallback when JSON doesn't have data)
        
        Args:
            query: Search query
            
        Returns:
            Search results
        """
        # Note: In production, you'd use a proper search API like Google Custom Search
        # For now, this is a placeholder
        return {
            'query': query,
            'message': 'Web search requires API key. Please add more data to companies.json'
        }
    
    def enrich_company_data(self, company):
        """
        Enrich company data by crawling their website
        
        Args:
            company: Company dictionary from JSON
            
        Returns:
            Enriched company data
        """
        if 'website' not in company:
            return company
        
        print(f"Enriching data for {company['name']} from {company['website']}")
        
        web_data = self.crawl_website(company['website'])
        
        if web_data:
            # Merge web data with JSON data
            company['web_content'] = web_data['content']
            company['web_title'] = web_data['title']
            
            # Add discovered emails/phones if not in JSON
            if not company.get('contacts', {}).get('email') and web_data['emails']:
                if 'contacts' not in company:
                    company['contacts'] = {}
                company['contacts']['discovered_emails'] = web_data['emails']
            
            if not company.get('contacts', {}).get('main_phone') and web_data['phones']:
                if 'contacts' not in company:
                    company['contacts'] = {}
                company['contacts']['discovered_phones'] = web_data['phones']
        
        return company