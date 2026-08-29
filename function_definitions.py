"""
Function Definitions for OpenAI Function Calling

Defines available skills/actions as function definitions that the LLM can understand
and call. This allows the LLM to know what capabilities MIND has and when to use them.
"""

import json
import logging
from typing import Dict, List, Any
import skills

logger = logging.getLogger(__name__)


# ==================== FUNCTION DEFINITIONS ====================

AVAILABLE_FUNCTIONS = [
    {
        "name": "get_current_time",
        "description": "Get the current time in HH:MM:SS format",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_current_date",
        "description": "Get the current date in YYYY-MM-DD format",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_datetime",
        "description": "Get both current date and time",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "open_website",
        "description": "Open a website in the default web browser",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The website URL to open (e.g., 'google.com', 'https://github.com')"
                }
            },
            "required": ["url"]
        }
    },
    {
        "name": "search_google",
        "description": "Search Google for a query and open results",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to look up on Google"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "open_youtube",
        "description": "Open YouTube or search for a video",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Optional: The video or channel to search for"
                }
            },
            "required": []
        }
    },
    {
        "name": "take_screenshot",
        "description": "Take a screenshot of the current screen",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_battery_info",
        "description": "Get current battery percentage and charging status",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_system_info",
        "description": "Get system information (CPU, memory, disk usage)",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "open_calculator",
        "description": "Open the system calculator application",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "open_file_manager",
        "description": "Open the file manager/explorer",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "lock_screen",
        "description": "Lock the computer screen",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "set_volume",
        "description": "Set the system volume level",
        "parameters": {
            "type": "object",
            "properties": {
                "volume_level": {
                    "type": "number",
                    "description": "Volume level 0-100"
                }
            },
            "required": ["volume_level"]
        }
    },
]


# ==================== FUNCTION EXECUTION MAPPING ====================

def execute_function(function_name: str, arguments: str) -> str:
    """
    Execute a function by name with the given arguments.
    
    Args:
        function_name: Name of the function to execute
        arguments: JSON string of function arguments
        
    Returns:
        String result of the function execution
    """
    
    try:
        # Parse arguments from JSON string
        args = json.loads(arguments) if isinstance(arguments, str) else arguments
    except json.JSONDecodeError:
        logger.error(f"Failed to parse arguments for {function_name}: {arguments}")
        return f"Error: Invalid arguments format"
    
    # Route to appropriate skill function
    try:
        if function_name == "get_current_time":
            result = skills.tell_time()
            
        elif function_name == "get_current_date":
            result = skills.tell_date()
            
        elif function_name == "get_datetime":
            result = skills.tell_datetime()
            
        elif function_name == "open_website":
            url = args.get("url", "")
            success = skills.open_website(url)
            result = f"{'Opened' if success else 'Failed to open'} website: {url}"
            
        elif function_name == "search_google":
            query = args.get("query", "")
            success = skills.open_google(query)
            result = f"{'Searching' if success else 'Failed to search'} Google for: {query}"
            
        elif function_name == "open_youtube":
            query = args.get("query", "")
            success = skills.open_youtube(query)
            result = f"{'Opening' if success else 'Failed to open'} YouTube for: {query}" if query else "Opening YouTube"
            
        elif function_name == "take_screenshot":
            result = skills.take_screenshot()
            
        elif function_name == "get_battery_info":
            result = skills.get_battery_info()
            
        elif function_name == "get_system_info":
            result = skills.get_system_info()
            
        elif function_name == "open_calculator":
            success = skills.open_application('calculator')
            result = f"{'Opened' if success else 'Failed to open'} calculator"
        elif function_name == "open_file_manager":
            import platform as _platform
            import subprocess
            try:
                if _platform.system() == 'Darwin':
                    subprocess.Popen(['open', os.path.expanduser('~')])
                elif _platform.system() == 'Windows':
                    subprocess.Popen(['explorer', os.path.expanduser('~')])
                else:
                    subprocess.Popen(['xdg-open', os.path.expanduser('~')])
                success = True
            except Exception:
                success = False
            result = f"{'Opened' if success else 'Failed to open'} file manager"
            
        elif function_name == "lock_screen":
            import platform as _platform
            import subprocess
            try:
                if _platform.system() == 'Darwin':
                    subprocess.run(['pmset', 'displaysleepnow'], check=True)
                elif _platform.system() == 'Windows':
                    subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'], check=True)
                else:
                    subprocess.run(['loginctl', 'lock-session'], check=True)
                success = True
            except Exception:
                success = False
            result = f"{'Locked' if success else 'Failed to lock'} screen"
            
        elif function_name == "set_volume":
            volume_level = args.get("volume_level", 50)
            success = skills.set_system_volume(int(volume_level))
            result = f"{'Set' if success else 'Failed to set'} volume to {volume_level}%"
            
        else:
            result = f"Unknown function: {function_name}"
        
        logger.info(f"Function '{function_name}' executed successfully")
        return result
        
    except Exception as e:
        logger.error(f"Error executing function '{function_name}': {e}")
        return f"Error executing {function_name}: {str(e)}"


def get_function_definitions() -> List[Dict]:
    """
    Get all available function definitions for the LLM.
    
    Returns:
        List of function definition dictionaries
    """
    return AVAILABLE_FUNCTIONS


if __name__ == "__main__":
    """Test function definitions."""
    print("=== Available Functions ===\n")
    for func in AVAILABLE_FUNCTIONS:
        print(f"• {func['name']}: {func['description']}")
    
    print(f"\nTotal functions: {len(AVAILABLE_FUNCTIONS)}")
