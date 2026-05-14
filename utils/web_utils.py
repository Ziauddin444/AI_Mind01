"""
Web Utilities Module

Provides centralized URL opening functionality.
Eliminates code duplication from open_google(), open_youtube(), open_github().
"""

import webbrowser
import logging
from typing import Optional, Dict


logger = logging.getLogger(__name__)


# Configuration for web services
WEB_SERVICES = {
    'google': {
        'home': 'https://www.google.com',
        'search': 'https://www.google.com/search?q={query}',
        'separator': '+',
    },
    'youtube': {
        'home': 'https://www.youtube.com',
        'search': 'https://www.youtube.com/results?search_query={query}',
        'separator': '+',
    },
    'github': {
        'home': 'https://www.github.com',
        'search': 'https://github.com/{query}',  # Profile lookup instead of search
        'separator': '',  # No separator needed for usernames
    },
    'stackoverflow': {
        'home': 'https://www.stackoverflow.com',
        'search': 'https://stackoverflow.com/search?q={query}',
        'separator': '+',
    },
    'wikipedia': {
        'home': 'https://www.wikipedia.org',
        'search': 'https://en.wikipedia.org/wiki/{query}',
        'separator': '_',
    },
}


def open_url_service(service: str, query: str = "") -> bool:
    """
    Generic function to open web services with optional search query.
    
    Args:
        service: Service name (e.g., 'google', 'youtube', 'github')
        query: Optional search query or username. Empty = open homepage.
    
    Returns:
        True if successful, False otherwise
    
    Example:
        open_url_service('google', 'python tutorials')
        open_url_service('youtube')  # Opens homepage
        open_url_service('github', 'ziauddin')  # Opens profile
    """
    if service.lower() not in WEB_SERVICES:
        available = ', '.join(WEB_SERVICES.keys())
        logger.error(f"Unknown service '{service}'. Available: {available}")
        return False
    
    service_config = WEB_SERVICES[service.lower()]
    
    try:
        if query:
            # Encode query with service-specific separator
            separator = service_config.get('separator', '+')
            if separator:
                encoded_query = query.replace(" ", separator)
            else:
                encoded_query = query
            
            url = service_config['search'].format(query=encoded_query)
            logger.info(f"Opening {service} search for: {query}")
        else:
            url = service_config['home']
            logger.info(f"Opening {service} homepage")
        
        webbrowser.open(url)
        return True
    
    except Exception as e:
        logger.error(f"Error opening {service}: {e}")
        return False


def open_url_direct(url: str) -> bool:
    """
    Open a URL directly without service lookup.
    
    Args:
        url: Website URL to open (with or without http/https prefix)
    
    Returns:
        True if successful, False otherwise
    """
    if not url or not isinstance(url, str):
        logger.error("Invalid URL: must be a non-empty string")
        return False
    
    try:
        # Add http:// if not present
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        logger.info(f"Opening website: {url}")
        webbrowser.open(url)
        return True
    
    except Exception as e:
        logger.error(f"Error opening website: {e}")
        return False


# Convenience wrappers for backward compatibility
def open_google(query: str = "") -> bool:
    """Open Google homepage or search for a query."""
    return open_url_service('google', query)


def open_youtube(query: str = "") -> bool:
    """Open YouTube homepage or search for a video."""
    return open_url_service('youtube', query)


def open_github(username: str = "") -> bool:
    """Open GitHub homepage or a specific user's profile."""
    return open_url_service('github', username)


def open_stackoverflow() -> bool:
    """Open Stack Overflow website."""
    return open_url_service('stackoverflow')


def open_website(url: str) -> bool:
    """Open a website by direct URL."""
    return open_url_direct(url)
