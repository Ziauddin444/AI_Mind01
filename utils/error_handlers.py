"""
Error Handler Utilities Module

Provides decorators and error handling utilities to reduce code duplication.
"""

import logging
import functools
from typing import Callable, Any, Optional, TypeVar


logger = logging.getLogger(__name__)


T = TypeVar('T')


def safe_execution(action_name: str, default_return: Any = None):
    """
    Decorator for safe function execution with automatic error handling and logging.
    
    Wraps function with try/except, logging, and default return value on error.
    Reduces ~50 lines of repeated error handling code.
    
    Args:
        action_name: Human-readable name of the action (for logging)
        default_return: Default value to return on error (typically False or None)
    
    Returns:
        Decorated function with built-in error handling
    
    Example:
        @safe_execution("opening website", default_return=False)
        def open_website(url):
            webbrowser.open(url)
            return True
    """
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> T:
            try:
                logger.info(f"Starting: {action_name}")
                result = func(*args, **kwargs)
                logger.info(f"Completed: {action_name}")
                return result
            except Exception as e:
                logger.error(f"Error during {action_name}: {e}")
                return default_return
        return wrapper
    return decorator


def log_call(func: Callable[..., T]) -> Callable[..., T]:
    """
    Decorator to log function calls with arguments and results.
    
    Useful for debugging and monitoring.
    
    Example:
        @log_call
        def process_data(data):
            return len(data)
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        func_name = func.__name__
        logger.debug(f"Calling {func_name} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"{func_name} returned: {result}")
        return result
    return wrapper


def log_performance(func: Callable[..., T]) -> Callable[..., T]:
    """
    Decorator to log function execution time.
    
    Useful for identifying performance bottlenecks.
    
    Example:
        @log_performance
        def heavy_computation():
            # ... computation ...
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        import time
        func_name = func.__name__
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        logger.info(f"{func_name} took {elapsed:.3f} seconds")
        return result
    return wrapper


class ErrorHandler:
    """Context manager for safe error handling."""
    
    def __init__(self, action_name: str, default_value: Any = None, silent: bool = False):
        """
        Initialize error handler context manager.
        
        Args:
            action_name: Description of the action
            default_value: Value to return on error
            silent: If True, don't log errors
        """
        self.action_name = action_name
        self.default_value = default_value
        self.silent = silent
        self.result = None
        self.error = None
    
    def __enter__(self):
        """Enter context."""
        if not self.silent:
            logger.info(f"Starting: {self.action_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context with error handling."""
        if exc_type is not None:
            if not self.silent:
                logger.error(f"Error during {self.action_name}: {exc_val}")
            self.error = exc_val
            return True  # Suppress exception
        if not self.silent:
            logger.info(f"Completed: {self.action_name}")
        return False


def handle_error(func: Callable[..., T], error_message: str = "An error occurred") -> Optional[T]:
    """
    Execute a function with error handling and return None on error.
    
    Args:
        func: Function to execute
        error_message: Message to log on error
    
    Returns:
        Function result or None if error
    """
    try:
        return func()
    except Exception as e:
        logger.error(f"{error_message}: {e}")
        return None
