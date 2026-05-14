"""
Core Skill Registry Module

Provides centralized skill mapping and execution.
Decouples skill definitions from function_definitions.py.
Enables plugin architecture for adding new skills.
"""

import logging
from typing import Callable, Dict, Any, Optional
import json


logger = logging.getLogger(__name__)


class SkillRegistry:
    """
    Central registry for all available skills.
    
    Maps skill names to executable functions.
    Enables dynamic skill discovery and execution.
    """
    
    def __init__(self):
        """Initialize empty skill registry."""
        self._skills: Dict[str, Dict[str, Any]] = {}
    
    def register(self, name: str, func: Callable, description: str = "", 
                 parameters: Dict = None) -> None:
        """
        Register a skill with the registry.
        
        Args:
            name: Skill identifier (e.g., 'get_time', 'open_website')
            func: Callable function to execute
            description: Human-readable description
            parameters: OpenAI function calling schema for parameters
        """
        self._skills[name] = {
            'func': func,
            'description': description,
            'parameters': parameters or {},
        }
        logger.info(f"Registered skill: {name}")
    
    def unregister(self, name: str) -> bool:
        """
        Remove a skill from the registry.
        
        Args:
            name: Skill identifier
        
        Returns:
            True if removed, False if not found
        """
        if name in self._skills:
            del self._skills[name]
            logger.info(f"Unregistered skill: {name}")
            return True
        return False
    
    def get_skill(self, name: str) -> Optional[Callable]:
        """
        Retrieve a skill function by name.
        
        Args:
            name: Skill identifier
        
        Returns:
            Callable function or None if not found
        """
        skill = self._skills.get(name)
        return skill['func'] if skill else None
    
    def execute(self, name: str, args: Dict = None) -> Optional[Any]:
        """
        Execute a skill by name with arguments.
        
        Args:
            name: Skill identifier
            args: Dictionary of function arguments
        
        Returns:
            Function result or None if skill not found
        """
        skill = self._skills.get(name)
        if not skill:
            logger.warning(f"Skill not found: {name}")
            return None
        
        try:
            func = skill['func']
            args = args or {}
            logger.info(f"Executing skill: {name} with args {args}")
            result = func(**args)
            logger.info(f"Skill {name} returned: {result}")
            return result
        except Exception as e:
            logger.error(f"Error executing skill {name}: {e}")
            return None
    
    def list_skills(self) -> Dict[str, str]:
        """
        List all registered skills with descriptions.
        
        Returns:
            Dictionary of {skill_name: description}
        """
        return {name: skill['description'] for name, skill in self._skills.items()}
    
    def get_openai_functions(self) -> list:
        """
        Get OpenAI function calling schema for all registered skills.
        
        Returns:
            List of function definitions compatible with OpenAI API
        """
        functions = []
        for name, skill in self._skills.items():
            function_def = {
                "name": name,
                "description": skill['description'],
                "parameters": skill['parameters'],
            }
            functions.append(function_def)
        return functions


# Global skill registry instance
_global_registry: Optional[SkillRegistry] = None


def get_registry() -> SkillRegistry:
    """
    Get the global skill registry (singleton).
    
    Returns:
        SkillRegistry instance
    """
    global _global_registry
    if _global_registry is None:
        _global_registry = SkillRegistry()
    return _global_registry


def reset_registry() -> None:
    """Reset the global registry (useful for testing)."""
    global _global_registry
    _global_registry = None
