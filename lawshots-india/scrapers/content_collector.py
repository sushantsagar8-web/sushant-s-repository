"""
Web Scrapers for LawShots India

Automated content collection from authoritative legal sources:
- Supreme Court of India
- High Courts
- Legal news portals
- Government sources
"""

import asyncio
import aiohttp
from typing import List, Dict, Optional, Any
from bs4 import BeautifulSoup
from datetime import datetime
import feedparser
import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class ScrapedContent:
    """Represents scraped content from a source"""
    title: str
    content: str
    source: str
    source_url: str
    published_at: datetime
    category: str
    metadata: Dict[str, Any] = None


class BaseScraper:
    """Base class for all scrapers"""
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
        self.source_name = "Unknown"
    
    async def fetch(self, url: str) -> Optional[str]:
        """Fetch content from URL"""
        try:
            async with self.session.get(url, timeout=30) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f"Failed to fetch {url}: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape content from source"""
        raise NotImplementedError


class SupremeCourtScraper(BaseScraper):
    """
    Scraper for Supreme Court of India
    Source: https://main.sci.gov.in
    """
    
    def __init__(self, session: aiohttp.ClientSession):
        super().__init__(session)
        self.source_name = "Supreme Court of India"
        self.base_url = "https://main.sci.gov.in"
        self.judgments_url = "https://main.sci.gov.in/supremecourt/judgment"
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape latest judgments from Supreme Court"""
        contents = []
        
        try:
            html = await self.fetch(self.judgments_url)
            if not html:
                return contents
            
            soup = BeautifulSoup(html, 'lxml')
            
            # Find judgment items (adjust selectors based on actual site structure)
            judgment_items = soup.select('.judgment-item') or soup.select('li')
            
            for item in judgment_items[:10]:  # Limit to 10 latest
                try:
                    title_elem = item.find('a') or item.find('h3')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text(strip=True)
                    link = title_elem.get('href', '')
                    if link and not link.startswith('http'):
                        link = self.base_url + link
                    
                    # Extract date if available
                    date_elem = item.find('span', class_='date') or item.find('small')
                    published_at = datetime.now()
                    if date_elem:
                        try:
                            date_str = date_elem.get_text(strip=True)
                            # Parse date string (format depends on site)
                            published_at = datetime.strptime(date_str, '%d-%m-%Y')
                        except:
                            pass
                    
                    content = ScrapedContent(
                        title=title,
                        content="",  # Will be fetched separately if needed
                        source=self.source_name,
                        source_url=link,
                        published_at=published_at,
                        category="Supreme Court",
                        metadata={"court": "Supreme Court of India"}
                    )
                    contents.append(content)
                    
                except Exception as e:
                    logger.error(f"Error parsing judgment item: {e}")
                    continue
            
            logger.info(f"Scraped {len(contents)} items from Supreme Court")
            
        except Exception as e:
            logger.error(f"Error scraping Supreme Court: {e}")
        
        return contents


class LiveLawScraper(BaseScraper):
    """
    Scraper for LiveLaw
    Source: https://www.livelaw.in
    """
    
    def __init__(self, session: aiohttp.ClientSession):
        super().__init__(session)
        self.source_name = "LiveLaw"
        self.base_url = "https://www.livelaw.in"
        self.rss_url = "https://www.livelaw.in/feed/"
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape latest news from LiveLaw RSS feed"""
        contents = []
        
        try:
            async with self.session.get(self.rss_url, timeout=30) as response:
                if response.status != 200:
                    return contents
                
                xml_content = await response.text()
                feed = feedparser.parse(xml_content)
                
                for entry in feed.entries[:15]:  # Limit to 15 latest
                    try:
                        published_at = datetime.now()
                        if hasattr(entry, 'published_parsed') and entry.published_parsed:
                            published_at = datetime.fromtimestamp(
                                datetime(*entry.published_parsed[:6]).timestamp()
                            )
                        
                        content = ScrapedContent(
                            title=entry.title,
                            content=entry.get('summary', ''),
                            source=self.source_name,
                            source_url=entry.link,
                            published_at=published_at,
                            category="Legal News",
                            metadata={
                                "author": entry.get('author', ''),
                                "tags": [tag.term for tag in entry.get('tags', [])]
                            }
                        )
                        contents.append(content)
                        
                    except Exception as e:
                        logger.error(f"Error parsing LiveLaw entry: {e}")
                        continue
                
                logger.info(f"Scraped {len(contents)} items from LiveLaw")
                
        except Exception as e:
            logger.error(f"Error scraping LiveLaw: {e}")
        
        return contents


class BarAndBenchScraper(BaseScraper):
    """
    Scraper for Bar and Bench
    Source: https://www.barandbench.com
    """
    
    def __init__(self, session: aiohttp.ClientSession):
        super().__init__(session)
        self.source_name = "Bar and Bench"
        self.base_url = "https://www.barandbench.com"
        self.rss_url = "https://www.barandbench.com/rss"
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape latest news from Bar and Bench RSS feed"""
        contents = []
        
        try:
            async with self.session.get(self.rss_url, timeout=30) as response:
                if response.status != 200:
                    return contents
                
                xml_content = await response.text()
                feed = feedparser.parse(xml_content)
                
                for entry in feed.entries[:15]:
                    try:
                        published_at = datetime.now()
                        if hasattr(entry, 'published_parsed') and entry.published_parsed:
                            published_at = datetime.fromtimestamp(
                                datetime(*entry.published_parsed[:6]).timestamp()
                            )
                        
                        content = ScrapedContent(
                            title=entry.title,
                            content=entry.get('summary', ''),
                            source=self.source_name,
                            source_url=entry.link,
                            published_at=published_at,
                            category="Legal News",
                            metadata={
                                "author": entry.get('author', ''),
                            }
                        )
                        contents.append(content)
                        
                    except Exception as e:
                        logger.error(f"Error parsing Bar and Bench entry: {e}")
                        continue
                
                logger.info(f"Scraped {len(contents)} items from Bar and Bench")
                
        except Exception as e:
            logger.error(f"Error scraping Bar and Bench: {e}")
        
        return contents


class PIBScraper(BaseScraper):
    """
    Scraper for Press Information Bureau
    Source: https://pib.gov.in
    """
    
    def __init__(self, session: aiohttp.ClientSession):
        super().__init__(session)
        self.source_name = "Press Information Bureau"
        self.base_url = "https://pib.gov.in"
        self.rss_url = "https://pib.gov.in/rssfeed.aspx"
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape latest press releases from PIB"""
        contents = []
        
        try:
            async with self.session.get(self.rss_url, timeout=30) as response:
                if response.status != 200:
                    return contents
                
                xml_content = await response.text()
                feed = feedparser.parse(xml_content)
                
                for entry in feed.entries[:10]:
                    try:
                        # Filter only law/justice related news
                        if any(keyword in entry.title.lower() for keyword in 
                               ['law', 'justice', 'legal', 'court', 'act', 'bill']):
                            
                            published_at = datetime.now()
                            if hasattr(entry, 'published_parsed') and entry.published_parsed:
                                published_at = datetime.fromtimestamp(
                                    datetime(*entry.published_parsed[:6]).timestamp()
                                )
                            
                            content = ScrapedContent(
                                title=entry.title,
                                content=entry.get('summary', ''),
                                source=self.source_name,
                                source_url=entry.link,
                                published_at=published_at,
                                category="Government",
                                metadata={
                                    "ministry": "Law and Justice",
                                }
                            )
                            contents.append(content)
                        
                    except Exception as e:
                        logger.error(f"Error parsing PIB entry: {e}")
                        continue
                
                logger.info(f"Scraped {len(contents)} items from PIB")
                
        except Exception as e:
            logger.error(f"Error scraping PIB: {e}")
        
        return contents


class TheHinduScraper(BaseScraper):
    """
    Scraper for The Hindu - Legal News
    Source: https://www.thehindu.com
    """
    
    def __init__(self, session: aiohttp.ClientSession):
        super().__init__(session)
        self.source_name = "The Hindu"
        self.base_url = "https://www.thehindu.com"
        self.legal_section = "https://www.thehindu.com/news/national/legal-news/"
    
    async def scrape(self) -> List[ScrapedContent]:
        """Scrape legal news from The Hindu"""
        contents = []
        
        try:
            html = await self.fetch(self.legal_section)
            if not html:
                return contents
            
            soup = BeautifulSoup(html, 'lxml')
            
            # Find article items
            articles = soup.select('article') or soup.select('.article')
            
            for article in articles[:10]:
                try:
                    title_elem = article.find('h3') or article.find('h2')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text(strip=True)
                    link_elem = article.find('a')
                    link = link_elem.get('href', '') if link_elem else ''
                    
                    if link and not link.startswith('http'):
                        link = self.base_url + link
                    
                    # Extract summary if available
                    summary_elem = article.find('p')
                    summary = summary_elem.get_text(strip=True) if summary_elem else ''
                    
                    published_at = datetime.now()
                    
                    content = ScrapedContent(
                        title=title,
                        content=summary,
                        source=self.source_name,
                        source_url=link,
                        published_at=published_at,
                        category="Legal News",
                        metadata={}
                    )
                    contents.append(content)
                    
                except Exception as e:
                    logger.error(f"Error parsing Hindu article: {e}")
                    continue
            
            logger.info(f"Scraped {len(contents)} items from The Hindu")
            
        except Exception as e:
            logger.error(f"Error scraping The Hindu: {e}")
        
        return contents


class ContentCollector:
    """
    Main content collector that orchestrates all scrapers
    """
    
    def __init__(self):
        self.scrapers = []
        self.session = None
    
    async def initialize(self):
        """Initialize HTTP session"""
        self.session = aiohttp.ClientSession(
            headers={
                'User-Agent': 'Mozilla/5.0 (compatible; LawShotsBot/1.0; +https://lawshots.in/bot)'
            }
        )
        
        # Initialize all scrapers
        self.scrapers = [
            SupremeCourtScraper(self.session),
            LiveLawScraper(self.session),
            BarAndBenchScraper(self.session),
            PIBScraper(self.session),
            TheHinduScraper(self.session),
        ]
    
    async def collect_all(self) -> List[ScrapedContent]:
        """Collect content from all sources"""
        if not self.session:
            await self.initialize()
        
        all_contents = []
        
        # Run all scrapers concurrently
        tasks = [scraper.scrape() for scraper in self.scrapers]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for result in results:
            if isinstance(result, Exception):
                logger.error(f"Scraper error: {result}")
            elif isinstance(result, list):
                all_contents.extend(result)
        
        # Remove duplicates based on title and source
        unique_contents = self._remove_duplicates(all_contents)
        
        # Sort by published date (newest first)
        unique_contents.sort(key=lambda x: x.published_at, reverse=True)
        
        logger.info(f"Collected {len(unique_contents)} unique items from all sources")
        return unique_contents
    
    def _remove_duplicates(self, contents: List[ScrapedContent]) -> List[ScrapedContent]:
        """Remove duplicate content"""
        seen = set()
        unique = []
        
        for content in contents:
            # Create a unique key from title and source
            key = f"{content.title.lower()}|{content.source}"
            
            if key not in seen:
                seen.add(key)
                unique.append(content)
        
        return unique
    
    async def close(self):
        """Close HTTP session"""
        if self.session:
            await self.session.close()


# Example usage
async def main():
    """Example of content collection"""
    collector = ContentCollector()
    
    try:
        await collector.initialize()
        contents = await collector.collect_all()
        
        print(f"\nCollected {len(contents)} articles:\n")
        for i, content in enumerate(contents[:5], 1):
            print(f"{i}. {content.title}")
            print(f"   Source: {content.source}")
            print(f"   Category: {content.category}")
            print(f"   Published: {content.published_at}")
            print(f"   URL: {content.source_url}")
            print()
    
    finally:
        await collector.close()


if __name__ == "__main__":
    asyncio.run(main())
