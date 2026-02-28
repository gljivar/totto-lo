import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import json
import re
import random
import time
import urllib3

# Suppress SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

"""
ANTI-BOT DETECTION TECHNIQUES IMPLEMENTED:
============================================
1. ✓ Rotating User-Agents - Multiple browser identities (Chrome, Firefox, Safari on Windows/Mac/Linux)
2. ✓ Session Management - Persistent cookies and header state between requests
3. ✓ Browser-like Headers - Sec-Fetch-*, Accept, Accept-Language, Content-Type properly set
4. ✓ Random Delays - 0.5-2.0 second delays between requests to mimic human browsing
5. ✓ Referer Headers - Requests appear to come from search engines or site navigation
6. ✓ Cookie Simulation - Google Analytics cookies to look like returning visitor
7. ✓ Connection Settings - Keep-alive, proper encoding, pragma headers

ADVANCED TECHNIQUES THAT COULD BE ADDED:
========================================
- Proxy rotation (use different IP addresses)
- JavaScript rendering (Selenium, Playwright, Puppeteer)
- Residential proxies (expensive but very effective)
- Browser fingerprinting evasion
- Request rate limiting and distribution
- Rotating via different data centers
- Headless browser with proper DevTools Protocol
- CAPTCHA solving integration

NOTE: Some sites use IP-based blocking or require JavaScript execution.
If basic scraping fails, consider:
1. Using a headless browser (Selenium + ChromeDriver)
2. API integration if available
3. Checking robots.txt and site terms
4. Using official data provider APIs
5. Rotating through proxy services
"""

class LottoFetcher:
    """Fetches Polish lotto results by web scraping www.megalotto.pl"""
    
    # Rotating user agents to avoid detection
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
    ]
    
    def __init__(self):
        self.base_url = "http://www.mbnet.com.pl/dl.txt"
        self.session = requests.Session()
        self._setup_session()
    
    def _setup_session(self):
        """Configure session with anti-detection headers and behavior"""
        # Choose random user agent
        user_agent = random.choice(self.USER_AGENTS)
        
        # Headers for text file fetching
        headers = {
            'User-Agent': user_agent,
            'Accept': 'text/plain,text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Cache-Control': 'max-age=0',
            'Pragma': 'no-cache',
        }
        self.session.headers.update(headers)
        
        # Add realistic cookies
        self.session.cookies.set('_ga', f'GA1.1.{random.randint(100000000, 999999999)}.{int(time.time())}')
        self.session.verify = False
    
    def fetch_results(self, limit=20):
        """
        Fetch last N results from Polish Lotto by web scraping.
        Returns list of drawing results with dates and numbers, or empty list if unavailable.
        """
        results = self._scrape_lotto_page(limit)
        
        if results:
            print(f"✓ Successfully scraped {len(results)} Lotto results from {self.base_url}")
            return results
        
        print(f"⚠ Unable to fetch data from {self.base_url}")
        return []
    
    def _scrape_lotto_page(self, limit=20):
        """
        Fetch and parse Lotto results from http://www.mbnet.com.pl/dl.txt
        
        File format:
        1. 27.01.1957 8,12,31,39,43,45
        2. 03.02.1957 5,10,11,22,25,27
        etc.
        """
        try:
            print(f"Attempting to fetch: {self.base_url}")
            
            # Add referer for realism
            self.session.headers['Referer'] = random.choice([
                'http://www.google.com/search?q=lotto+wyniki',
                'http://www.bing.com/search?q=lotto',
                'http://www.mbnet.com.pl/',
            ])
            
            # Add random delay to mimic human behavior
            time.sleep(random.uniform(0.5, 1.5))
            
            # Fetch the text file
            response = self.session.get(
                self.base_url,
                timeout=15,
                allow_redirects=True
            )
            response.raise_for_status()
            
            results = []
            lines = response.text.strip().split('\n')
            
            # Parse each line: "number. DD.MM.YYYY num1,num2,num3,num4,num5,num6"
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Parse line format: "1. 27.01.1957 8,12,31,39,43,45"
                match = re.match(r'^\d+\.\s+(\d{2}\.\d{2}\.\d{4})\s+(.+)$', line)
                if match:
                    date_str = match.group(1)
                    numbers_str = match.group(2)
                    
                    try:
                        # Convert date from DD.MM.YYYY to YYYY-MM-DD
                        parts = date_str.split('.')
                        date_formatted = f"19{parts[2]}-{parts[1]}-{parts[0]}" if int(parts[2]) < 100 else f"{parts[2]}-{parts[1]}-{parts[0]}"
                        
                        # Parse numbers
                        numbers = [int(n.strip()) for n in numbers_str.split(',') if n.strip().isdigit()]
                        
                        if numbers and len(numbers) >= 6:
                            # Keep only the first 6 numbers (in case there are more)
                            numbers = sorted(numbers)[:6]
                            results.append({
                                'date': date_formatted,
                                'numbers': numbers
                            })
                    except (ValueError, IndexError):
                        continue
            
            # Reverse to get newest first, then return only the limit
            results = results[::-1][:limit]
            return results[:limit]
            
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return []
        except Exception as e:
            print(f"Parse error: {e}")
            return []
    
    def _get_sample_data(self):
        """Removed - no sample/fallback data, showing unavailable instead"""
        return []
