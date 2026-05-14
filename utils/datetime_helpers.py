"""
Datetime Utilities Module

Provides centralized date/time formatting functions for voice-friendly output.
Eliminates code duplication from tell_time(), tell_date(), tell_datetime().
"""

import logging
from datetime import datetime
from typing import Tuple


logger = logging.getLogger(__name__)


def format_time(custom_datetime: datetime = None) -> str:
    """
    Format current time for voice output.
    
    Args:
        custom_datetime: Optional datetime object. Uses now() if not provided.
    
    Returns:
        Formatted time string (e.g., "3:45 PM")
    """
    try:
        dt = custom_datetime or datetime.now()
        time_str = dt.strftime("%I:%M %p")
        logger.debug(f"Formatted time: {time_str}")
        return time_str
    except Exception as e:
        logger.error(f"Error formatting time: {e}")
        return "Unable to get the current time"


def format_date(custom_datetime: datetime = None) -> str:
    """
    Format current date for voice output.
    
    Args:
        custom_datetime: Optional datetime object. Uses now() if not provided.
    
    Returns:
        Formatted date string (e.g., "Monday, November 29, 2025")
    """
    try:
        dt = custom_datetime or datetime.now()
        date_str = dt.strftime("%A, %B %d, %Y")
        logger.debug(f"Formatted date: {date_str}")
        return date_str
    except Exception as e:
        logger.error(f"Error formatting date: {e}")
        return "Unable to get the current date"


def format_datetime(custom_datetime: datetime = None) -> str:
    """
    Format current date and time combined for voice output.
    
    Args:
        custom_datetime: Optional datetime object. Uses now() if not provided.
    
    Returns:
        Combined date and time string (e.g., "It is Monday, November 29, 2025 at 3:45 PM")
    """
    try:
        dt = custom_datetime or datetime.now()
        date_str = format_date(dt)
        time_str = format_time(dt)
        result = f"It is {date_str} at {time_str}"
        logger.debug(f"Formatted datetime: {result}")
        return result
    except Exception as e:
        logger.error(f"Error formatting datetime: {e}")
        return "Unable to get the current date and time"


def get_current_time_components() -> Tuple[str, str]:
    """
    Get time and date as separate components for flexible formatting.
    
    Returns:
        Tuple of (time_str, date_str)
    """
    return format_time(), format_date()
