"""
Utilities Package

Centralized utilities for date/time formatting, web operations, and error handling.
Reduces code duplication and improves maintainability.
"""

from .datetime_helpers import (
    format_time,
    format_date,
    format_datetime,
    get_current_time_components,
)

from .web_utils import (
    open_url_service,
    open_url_direct,
    open_google,
    open_youtube,
    open_github,
    open_stackoverflow,
    open_website,
)

from .error_handlers import (
    safe_execution,
    log_call,
    log_performance,
    ErrorHandler,
    handle_error,
)

__all__ = [
    # datetime_helpers
    'format_time',
    'format_date',
    'format_datetime',
    'get_current_time_components',
    
    # web_utils
    'open_url_service',
    'open_url_direct',
    'open_google',
    'open_youtube',
    'open_github',
    'open_stackoverflow',
    'open_website',
    
    # error_handlers
    'safe_execution',
    'log_call',
    'log_performance',
    'ErrorHandler',
    'handle_error',
]
