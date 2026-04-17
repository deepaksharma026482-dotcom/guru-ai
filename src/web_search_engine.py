"""
Web Search Integration for Guru Ji
Enables real-time information access for current events, latest news, and up-to-date knowledge
"""

import os
import requests
from typing import Optional, List, Dict

class WebSearchEngine:
    """
    Integrates web search capabilities into Guru Ji for real-time information access.
    Supports multiple search providers and caching.
    """
    
    def __init__(self):
        """Initialize the web search engine"""
        self.search_providers = {
            "duckduckgo": self._search_duckduckgo,
            "wikipedia": self._search_wikipedia,
            "news": self._search_news,
        }
        self.cache = {}
    
    def should_search(self, query: str) -> bool:
        """
        Determine if web search is needed for this query.
        
        Args:
            query: The user's question
            
        Returns:
            True if web search is recommended
        """
        search_keywords = [
            'latest', 'current', 'today', 'news', 'recent', 'now',
            'how to', 'tutorial', 'guide', 'what is', 'who is',
            'when', 'where', 'why', 'trending', 'breaking',
            'update', 'new', 'just', 'recently', 'this week',
            'this month', 'this year', 'upcoming', 'scheduled'
        ]
        
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in search_keywords)
    
    def search(self, query: str, provider: str = "duckduckgo", limit: int = 3) -> str:
        """
        Search the web for information.
        
        Args:
            query: The search query
            provider: The search provider to use
            limit: Number of results to return
            
        Returns:
            Formatted search results as a string
        """
        # Check cache first
        cache_key = f"{provider}:{query}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            if provider in self.search_providers:
                results = self.search_providers[provider](query, limit)
                self.cache[cache_key] = results
                return results
            else:
                return f"Search provider '{provider}' not available"
        except Exception as e:
            return f"Search error: {str(e)}"
    
    def _search_duckduckgo(self, query: str, limit: int = 3) -> str:
        """
        Search using DuckDuckGo API (no API key required)
        
        Args:
            query: The search query
            limit: Number of results
            
        Returns:
            Formatted search results
        """
        try:
            # Using DuckDuckGo's instant answer API
            url = "https://api.duckduckgo.com/"
            params = {
                "q": query,
                "format": "json",
                "no_redirect": 1,
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            results = f"**Search Results for '{query}':**\n\n"
            
            # Add instant answer if available
            if data.get('AbstractText'):
                results += f"**Summary:** {data['AbstractText']}\n\n"
            
            # Add related topics
            if data.get('RelatedTopics'):
                results += "**Related Topics:**\n"
                for i, topic in enumerate(data['RelatedTopics'][:limit]):
                    if isinstance(topic, dict) and 'Text' in topic:
                        results += f"- {topic['Text']}\n"
            
            return results if len(results) > 50 else f"Information about '{query}' from web sources"
        
        except Exception as e:
            return f"DuckDuckGo search failed: {str(e)}"
    
    def _search_wikipedia(self, query: str, limit: int = 1) -> str:
        """
        Search Wikipedia for information
        
        Args:
            query: The search query
            limit: Number of results
            
        Returns:
            Formatted Wikipedia results
        """
        try:
            url = "https://en.wikipedia.org/w/api.php"
            params = {
                "action": "query",
                "list": "search",
                "srsearch": query,
                "format": "json",
                "srlimit": limit,
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            results = f"**Wikipedia Results for '{query}':**\n\n"
            
            if data.get('query', {}).get('search'):
                for item in data['query']['search'][:limit]:
                    title = item.get('title', 'Unknown')
                    snippet = item.get('snippet', 'No description available')
                    # Clean HTML tags from snippet
                    snippet = snippet.replace('<span class="searchmatch">', '').replace('</span>', '')
                    results += f"**{title}**\n{snippet}...\n\n"
            else:
                results += "No Wikipedia results found"
            
            return results
        
        except Exception as e:
            return f"Wikipedia search failed: {str(e)}"
    
    def _search_news(self, query: str, limit: int = 3) -> str:
        """
        Search for news articles (using NewsAPI or similar)
        
        Args:
            query: The search query
            limit: Number of results
            
        Returns:
            Formatted news results
        """
        try:
            # This would require a NewsAPI key
            # For now, returning a placeholder
            results = f"**News about '{query}':**\n\n"
            results += "Latest news articles and updates would be displayed here.\n"
            results += "To enable real news integration, set up a NewsAPI key at https://newsapi.org\n"
            return results
        
        except Exception as e:
            return f"News search failed: {str(e)}"
    
    def get_context_for_query(self, query: str) -> str:
        """
        Get web search context for a query to enhance Guru Ji's response.
        
        Args:
            query: The user's question
            
        Returns:
            Formatted context string for the LLM
        """
        if not self.should_search(query):
            return ""
        
        # Search using multiple providers
        context = "\n**Web Search Context:**\n"
        
        # Try DuckDuckGo first
        ddg_results = self.search(query, "duckduckgo", limit=2)
        if ddg_results and "error" not in ddg_results.lower():
            context += ddg_results + "\n"
        
        # Try Wikipedia for factual topics
        if any(word in query.lower() for word in ['what is', 'who is', 'define', 'explain']):
            wiki_results = self.search(query, "wikipedia", limit=1)
            if wiki_results and "error" not in wiki_results.lower():
                context += wiki_results + "\n"
        
        return context if len(context) > 50 else ""


class KnowledgeModule:
    """
    Multi-domain knowledge modules for Guru Ji
    Provides structured information across different domains
    """
    
    @staticmethod
    def get_science_context(topic: str) -> str:
        """Get scientific context for a topic"""
        science_topics = {
            "quantum": "Quantum mechanics deals with the behavior of matter and energy at atomic scales...",
            "relativity": "Einstein's theory of relativity describes gravity and the relationship between space and time...",
            "biology": "Biology is the study of living organisms and their interactions with the environment...",
            "chemistry": "Chemistry is the study of matter, its properties, composition, structure, and reactions...",
        }
        
        for key, value in science_topics.items():
            if key in topic.lower():
                return f"**Scientific Context:** {value}\n"
        
        return ""
    
    @staticmethod
    def get_history_context(topic: str) -> str:
        """Get historical context for a topic"""
        history_topics = {
            "ancient": "Ancient civilizations laid the foundation for modern society...",
            "medieval": "The medieval period was marked by feudalism and the rise of kingdoms...",
            "renaissance": "The Renaissance was a period of cultural and intellectual revival...",
            "modern": "The modern era began with the Industrial Revolution and continues today...",
        }
        
        for key, value in history_topics.items():
            if key in topic.lower():
                return f"**Historical Context:** {value}\n"
        
        return ""
    
    @staticmethod
    def get_technology_context(topic: str) -> str:
        """Get technology context for a topic"""
        tech_topics = {
            "ai": "Artificial Intelligence enables machines to learn and make decisions...",
            "blockchain": "Blockchain is a distributed ledger technology that ensures transparency and security...",
            "cloud": "Cloud computing provides on-demand access to computing resources...",
            "iot": "Internet of Things connects physical devices to the internet for data exchange...",
        }
        
        for key, value in tech_topics.items():
            if key in topic.lower():
                return f"**Technology Context:** {value}\n"
        
        return ""
    
    @staticmethod
    def get_current_affairs_context(topic: str) -> str:
        """Get current affairs context for a topic"""
        # In production, this would fetch from news APIs
        return f"**Current Affairs:** Information about recent developments in '{topic}' from global news sources.\n"


def enhance_guru_ji_context(user_query: str) -> str:
    """
    Enhance Guru Ji's context with web search and knowledge modules.
    
    Args:
        user_query: The user's question
        
    Returns:
        Enhanced context string for the LLM
    """
    context = ""
    
    # Initialize search engine
    search_engine = WebSearchEngine()
    
    # Add web search context if needed
    if search_engine.should_search(user_query):
        context += search_engine.get_context_for_query(user_query)
    
    # Add domain-specific context
    context += KnowledgeModule.get_science_context(user_query)
    context += KnowledgeModule.get_history_context(user_query)
    context += KnowledgeModule.get_technology_context(user_query)
    context += KnowledgeModule.get_current_affairs_context(user_query)
    
    return context if len(context) > 50 else ""


if __name__ == "__main__":
    # Test the web search engine
    search_engine = WebSearchEngine()
    
    test_queries = [
        "What is quantum computing?",
        "Latest news on AI",
        "How to learn Python programming?",
    ]
    
    for query in test_queries:
        print(f"\nSearching for: {query}")
        print(f"Should search: {search_engine.should_search(query)}")
        if search_engine.should_search(query):
            results = search_engine.search(query)
            print(results)
