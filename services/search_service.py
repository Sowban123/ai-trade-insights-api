from duckduckgo_search import DDGS
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


class SearchService:
    """Service for web searching using DuckDuckGo"""
    
    def __init__(self):
        self.ddgs = DDGS()
    
    def search_sector_news(self, sector: str, max_results: int = 10) -> List[Dict[str, str]]:
        """
        Search for recent news and information about a sector
        
        Args:
            sector: Sector name to search for
            max_results: Maximum number of results to return
            
        Returns:
            List of search results with title, body, and href
        """
        try:
            # Construct search query
            query = f"{sector} sector India market trends news analysis 2026"
            
            logger.info(f"Searching for: {query}")
            
            # Perform search
            results = []
            search_results = self.ddgs.text(query, max_results=max_results)
            
            for result in search_results:
                results.append({
                    "title": result.get("title", ""),
                    "body": result.get("body", ""),
                    "url": result.get("href", ""),
                })
            
            logger.info(f"Found {len(results)} results for {sector}")
            return results
            
        except Exception as e:
            logger.error(f"Error searching for {sector}: {str(e)}")
            return []
    
    def search_market_data(self, sector: str) -> Dict[str, any]:
        """
        Search for specific market data about a sector
        
        Args:
            sector: Sector name
            
        Returns:
            Dictionary with categorized search results
        """
        try:
            results = {
                "news": [],
                "trends": [],
                "opportunities": []
            }
            
            # Search for news
            news_query = f"{sector} India latest news 2026"
            news_results = self.ddgs.text(news_query, max_results=5)
            results["news"] = [
                {"title": r.get("title"), "body": r.get("body"), "url": r.get("href")}
                for r in news_results
            ]
            
            # Search for trends
            trends_query = f"{sector} India market trends growth 2026"
            trends_results = self.ddgs.text(trends_query, max_results=5)
            results["trends"] = [
                {"title": r.get("title"), "body": r.get("body"), "url": r.get("href")}
                for r in trends_results
            ]
            
            # Search for opportunities
            opportunities_query = f"{sector} India investment opportunities business 2026"
            opportunities_results = self.ddgs.text(opportunities_query, max_results=5)
            results["opportunities"] = [
                {"title": r.get("title"), "body": r.get("body"), "url": r.get("href")}
                for r in opportunities_results
            ]
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching market data for {sector}: {str(e)}")
            return {"news": [], "trends": [], "opportunities": []}
    
    def format_search_results(self, results: List[Dict[str, str]]) -> str:
        """
        Format search results into readable text
        
        Args:
            results: List of search results
            
        Returns:
            Formatted string of results
        """
        if not results:
            return "No search results found."
        
        formatted = []
        for i, result in enumerate(results, 1):
            formatted.append(f"\n{i}. {result['title']}")
            formatted.append(f"   {result['body']}")
            formatted.append(f"   Source: {result['url']}\n")
        
        return "\n".join(formatted)
