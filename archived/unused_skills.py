"""
ARCHIVED: Unused Skills Module

This module contains skill functions that are currently unused but kept for reference.
These functions are not exposed in the main MIND interface but can be easily re-enabled if needed.

Functions in this module:
- open_youtube() - Search YouTube (alternative to web_utils)
- open_github() - Open GitHub user profile
- open_stackoverflow() - Open Stack Overflow
- lock_screen() - Lock the computer
- set_volume() - Set system volume
- get_battery_info() - Get battery status
- open_calculator() - Open system calculator
- get_volume() - Get current volume

Reason for archiving:
- Low usage in current workflow
- Experimental implementations
- Superseded by better implementations in utils/

To re-enable any of these functions:
1. Move function to skills.py
2. Add to function_definitions.py if needed
3. Add tests in tests/
4. Update documentation

Archived Date: May 15, 2026
"""

import subprocess
import platform
import logging
import psutil
from typing import Optional, Dict


logger = logging.getLogger(__name__)


# ==================== ARCHIVED: SYSTEM APPLICATIONS ====================

# These are archived platform-specific application paths
# Archive reason: Low usage, complexity with platform detection

APPLICATIONS_ARCHIVE = {
    'calculator': {
        'Darwin': '/Applications/Calculator.app',  # macOS
        'Windows': 'calc',  # Windows
        'Linux': 'gnome-calculator',  # Linux
    },
    'file_manager': {
        'Darwin': '/System/Library/CoreServices/Finder.app',  # macOS
        'Windows': 'explorer',  # Windows
        'Linux': 'nautilus',  # Linux (can vary)
    },
    'terminal': {
        'Darwin': '/Applications/Utilities/Terminal.app',  # macOS
        'Windows': 'cmd',  # Windows
        'Linux': 'gnome-terminal',  # Linux
    },
    'notepad': {
        'Darwin': '/Applications/TextEdit.app',  # macOS
        'Windows': 'notepad',  # Windows
        'Linux': 'gedit',  # Linux
    },
}


def open_calculator() -> bool:
    """
    ARCHIVED: Open the system calculator application.
    
    Archive reason: Low usage in voice assistant workflow.
    Alternative: Use web_utils.open_website('wolframalpha.com') for calculations.
    
    Returns:
        True if successful, False otherwise
    """
    try:
        system = platform.system()
        app_path = APPLICATIONS_ARCHIVE['calculator'].get(system)
        
        if not app_path:
            logger.warning(f"Calculator not supported on {system}")
            return False
        
        if system == 'Darwin':
            subprocess.Popen(['open', app_path])
        else:
            subprocess.Popen(app_path)
        
        logger.info("Opened calculator")
        return True
    
    except Exception as e:
        logger.error(f"Error opening calculator: {e}")
        return False


def open_file_manager() -> bool:
    """
    ARCHIVED: Open the file manager/explorer.
    
    Archive reason: Limited use in voice-controlled interface.
    
    Returns:
        True if successful, False otherwise
    """
    try:
        system = platform.system()
        app_path = APPLICATIONS_ARCHIVE['file_manager'].get(system)
        
        if not app_path:
            logger.warning(f"File manager not supported on {system}")
            return False
        
        if system == 'Darwin':
            subprocess.Popen(['open', app_path])
        else:
            subprocess.Popen(app_path)
        
        logger.info("Opened file manager")
        return True
    
    except Exception as e:
        logger.error(f"Error opening file manager: {e}")
        return False


def open_terminal() -> bool:
    """
    ARCHIVED: Open the system terminal/command prompt.
    
    Archive reason: Security consideration for voice control.
    
    Returns:
        True if successful, False otherwise
    """
    try:
        system = platform.system()
        app_path = APPLICATIONS_ARCHIVE['terminal'].get(system)
        
        if not app_path:
            logger.warning(f"Terminal not supported on {system}")
            return False
        
        if system == 'Darwin':
            subprocess.Popen(['open', app_path])
        else:
            subprocess.Popen(app_path)
        
        logger.info("Opened terminal")
        return True
    
    except Exception as e:
        logger.error(f"Error opening terminal: {e}")
        return False


def open_notepad() -> bool:
    """
    ARCHIVED: Open text editor/notepad.
    
    Archive reason: Low usage in voice workflow.
    
    Returns:
        True if successful, False otherwise
    """
    try:
        system = platform.system()
        app_path = APPLICATIONS_ARCHIVE['notepad'].get(system)
        
        if not app_path:
            logger.warning(f"Notepad not supported on {system}")
            return False
        
        if system == 'Darwin':
            subprocess.Popen(['open', app_path])
        else:
            subprocess.Popen(app_path)
        
        logger.info("Opened notepad")
        return True
    
    except Exception as e:
        logger.error(f"Error opening notepad: {e}")
        return False


# ==================== ARCHIVED: SYSTEM CONTROL ====================

def lock_screen() -> bool:
    """
    ARCHIVED: Lock the computer screen.
    
    Archive reason: Security concern for voice control. Re-enable with caution.
    
    Returns:
        True if successful, False otherwise
    """
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            # Use osascript to lock screen via Keychain
            script = "osascript -e 'tell application \"System Events\" to key code 12 using {control down, command down}'"
            subprocess.run(script, shell=True, check=True)
        
        elif system == 'Windows':
            subprocess.run('rundll32.exe user32.dll,LockWorkStation', check=True)
        
        elif system == 'Linux':
            subprocess.run(['gnome-screensaver-command', '-l'], check=True)
        
        logger.info("Screen locked")
        return True
    
    except Exception as e:
        logger.error(f"Error locking screen: {e}")
        return False


def set_volume(volume_level: float) -> bool:
    """
    ARCHIVED: Set the system volume level.
    
    Archive reason: Platform-specific implementation is complex and error-prone.
    Consider: Use specialized library or system integration.
    
    Args:
        volume_level: Volume 0-100
    
    Returns:
        True if successful, False otherwise
    """
    if not isinstance(volume_level, (int, float)) or volume_level < 0 or volume_level > 100:
        logger.error("Volume must be between 0 and 100")
        return False
    
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            # Use osascript to set volume
            script = f"osascript -e 'set volume output volume {int(volume_level / 100 * 16)}'"
            subprocess.run(script, shell=True, check=True)
        
        elif system == 'Windows':
            # Would need Windows Audio API (more complex)
            logger.warning("Volume control not fully implemented for Windows")
            return False
        
        elif system == 'Linux':
            # Use amixer
            percentage = int(volume_level)
            subprocess.run(['amixer', 'set', 'Master', f'{percentage}%'], check=True)
        
        logger.info(f"Volume set to {volume_level}%")
        return True
    
    except Exception as e:
        logger.error(f"Error setting volume: {e}")
        return False


def get_volume() -> Optional[str]:
    """
    ARCHIVED: Get the current system volume level.
    
    Archive reason: Complex platform-specific implementation.
    
    Returns:
        Volume level as string (e.g., "75%"), or None if error
    """
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            script = "osascript -e 'output volume of (get volume settings)'"
            result = subprocess.check_output(script, shell=True).decode().strip()
            return f"{result}%"
        
        elif system == 'Linux':
            result = subprocess.check_output(['amixer', 'get', 'Master']).decode()
            # Parse output - varies by system
            lines = result.split('\n')
            for line in lines:
                if '%' in line:
                    return line.strip()
        
        logger.warning("Volume reading not implemented for this system")
        return None
    
    except Exception as e:
        logger.error(f"Error reading volume: {e}")
        return None


# ==================== ARCHIVED: SYSTEM INFO ====================

def get_battery_info() -> Optional[str]:
    """
    ARCHIVED: Get current battery percentage and charging status.
    
    Archive reason: Limited use case in voice assistant.
    Alternative: Use psutil library directly if needed.
    
    Returns:
        Battery info as string, or None if error or no battery detected
    """
    try:
        # Check if psutil.sensors_battery is available
        if not hasattr(psutil, 'sensors_battery'):
            logger.warning("Battery info not available on this system")
            return None
        
        battery = psutil.sensors_battery()
        
        if battery is None:
            logger.warning("No battery detected (likely desktop computer)")
            return None
        
        percent = battery.percent
        is_charging = battery.power_plugged
        status = "charging" if is_charging else "discharging"
        
        result = f"Battery is {percent}% {status}."
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting battery info: {e}")
        return None


# ==================== ARCHIVED: EXPERIMENTAL ====================

def think_with_context(
    prompt: str,
    conversation_history: list = None,
    system_prompt: str = None,
    model: str = None
) -> Optional[str]:
    """
    ARCHIVED: EXPERIMENTAL: Process prompt with full conversation context.
    
    Archive reason: Experimental feature. Not fully tested.
    Status: Incomplete implementation.
    
    This was intended to support multi-turn conversations but is not
    currently used in the main MIND flow.
    
    Args:
        prompt: User's prompt
        conversation_history: List of previous messages
        system_prompt: Custom system prompt
        model: Optional model name
    
    Returns:
        Response string, or None if error
    """
    logger.warning("⚠️ think_with_context() is experimental and not fully implemented")
    # Stub - full implementation would require:
    # - Conversation history management
    # - Token counting to stay within limits
    # - Cache management for long conversations
    return None


def listen_continuous(callback, language: str = "en-US", timeout: int = 10):
    """
    ARCHIVED: EXPERIMENTAL: Continuously listen and process audio.
    
    Archive reason: Experimental. Background listening handled by wake_word.py instead.
    
    Args:
        callback: Function to call with recognized text
        language: Language code
        timeout: Listening timeout
    """
    logger.warning("⚠️ listen_continuous() is experimental. Use WakeWordDetector instead.")
    # This was an early attempt at background listening.
    # WakeWordDetector now provides better implementation.
    pass


def speak_async(text: str) -> bool:
    """
    ARCHIVED: EXPERIMENTAL: Async speech synthesis.
    
    Archive reason: Not used. Main speak() function handles both sync and async cases.
    
    Args:
        text: Text to speak
    
    Returns:
        True if started successfully
    """
    logger.warning("⚠️ speak_async() is archived. Use voice.speak(text, wait=False) instead.")
    return False
