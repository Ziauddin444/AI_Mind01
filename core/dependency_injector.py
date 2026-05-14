"""
Dependency Injector Module

Provides dependency injection for MIND class to reduce coupling.
Makes testing easier and components more modular.
"""

import logging
from typing import Optional, Callable, Any


logger = logging.getLogger(__name__)


class DIContainer:
    """
    Simple dependency injection container.
    
    Stores and provides dependencies without tight coupling.
    """
    
    def __init__(self):
        """Initialize empty container."""
        self._singletons: dict = {}
        self._factories: dict = {}
    
    def register_singleton(self, key: str, instance: Any) -> None:
        """
        Register a singleton instance.
        
        Args:
            key: Unique identifier for the dependency
            instance: The singleton instance
        """
        self._singletons[key] = instance
        logger.debug(f"Registered singleton: {key}")
    
    def register_factory(self, key: str, factory: Callable) -> None:
        """
        Register a factory function.
        
        Args:
            key: Unique identifier for the dependency
            factory: Callable that creates instances
        """
        self._factories[key] = factory
        logger.debug(f"Registered factory: {key}")
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a dependency by key.
        
        Returns singleton if registered, otherwise calls factory.
        
        Args:
            key: Dependency identifier
        
        Returns:
            Dependency instance or None if not found
        """
        # Check singletons first
        if key in self._singletons:
            return self._singletons[key]
        
        # Check factories
        if key in self._factories:
            try:
                instance = self._factories[key]()
                return instance
            except Exception as e:
                logger.error(f"Error creating dependency '{key}': {e}")
                return None
        
        logger.warning(f"Dependency not found: {key}")
        return None
    
    def has(self, key: str) -> bool:
        """Check if a dependency is registered."""
        return key in self._singletons or key in self._factories
    
    def clear(self) -> None:
        """Clear all registered dependencies."""
        self._singletons.clear()
        self._factories.clear()


# Global DI container
_global_container: Optional[DIContainer] = None


def get_container() -> DIContainer:
    """
    Get the global DI container (singleton).
    
    Returns:
        DIContainer instance
    """
    global _global_container
    if _global_container is None:
        _global_container = DIContainer()
    return _global_container


def reset_container() -> None:
    """Reset the global DI container (useful for testing)."""
    global _global_container
    _global_container = None


# Convenience functions for common dependencies

def register_dependency(key: str, instance: Any) -> None:
    """Register a singleton dependency."""
    get_container().register_singleton(key, instance)


def get_dependency(key: str) -> Optional[Any]:
    """Get a dependency."""
    return get_container().get(key)


def has_dependency(key: str) -> bool:
    """Check if a dependency is registered."""
    return get_container().has(key)
