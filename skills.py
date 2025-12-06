"""
Skills Module - Action Execution and System Commands

Provides functions to execute various actions on the system such as:
- Opening websites in browser
- Retrieving current time and date
- Launching applications
- Taking screenshots
- Controlling system volume
- Getting system information (battery, CPU, memory)
"""

import webbrowser
import subprocess
import platform
import logging
import os
import pyautogui
import psutil
from datetime import datetime
from typing import Optional, List, Dict


logger = logging.getLogger(__name__)


# ==================== WEB BROWSING ====================

def open_website(url: str) -> bool:
    """
    Open a website in the default web browser.
    
    Args:
        url: Website URL to open. Can include or exclude 'http://' prefix.
    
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


def open_google(query: str = "") -> bool:
    """
    Open Google or search Google for a query.
    
    Args:
        query: Optional search query. If empty, opens Google homepage.
    
    Returns:
        True if successful, False otherwise
    """
    
    try:
        if query:
            # URL encode the query and search
            search_query = query.replace(" ", "+")
            url = f"https://www.google.com/search?q={search_query}"
            logger.info(f"Searching Google for: {query}")
        else:
            url = "https://www.google.com"
            logger.info("Opening Google homepage")
        
        webbrowser.open(url)
        return True
    
    except Exception as e:
        logger.error(f"Error opening Google: {e}")
        return False


def open_youtube(query: str = "") -> bool:
    """
    Open YouTube or search for a video.
    
    Args:
        query: Optional search query. If empty, opens YouTube homepage.
    
    Returns:
        True if successful, False otherwise
    """
    
    try:
        if query:
            # URL encode the query
            search_query = query.replace(" ", "+")
            url = f"https://www.youtube.com/results?search_query={search_query}"
            logger.info(f"Searching YouTube for: {query}")
        else:
            url = "https://www.youtube.com"
            logger.info("Opening YouTube homepage")
        
        webbrowser.open(url)
        return True
    
    except Exception as e:
        logger.error(f"Error opening YouTube: {e}")
        return False


def open_github(username: str = "") -> bool:
    """
    Open GitHub or a specific GitHub user's profile.
    
    Args:
        username: Optional GitHub username. If empty, opens GitHub homepage.
    
    Returns:
        True if successful, False otherwise
    """
    
    try:
        if username:
            url = f"https://github.com/{username}"
            logger.info(f"Opening GitHub profile: {username}")
        else:
            url = "https://www.github.com"
            logger.info("Opening GitHub homepage")
        
        webbrowser.open(url)
        return True
    
    except Exception as e:
        logger.error(f"Error opening GitHub: {e}")
        return False


def open_stackoverflow() -> bool:
    """
    Open Stack Overflow website.
    
    Returns:
        True if successful, False otherwise
    """
    return open_website("https://www.stackoverflow.com")


# ==================== TIME & DATE ====================

def tell_time() -> str:
    """
    Get the current time as a formatted string suitable for voice output.
    
    Returns:
        Current time as string (e.g., "3:45 PM")
    """
    
    try:
        current_time = datetime.now().strftime("%I:%M %p")
        logger.info(f"Current time: {current_time}")
        return current_time
    
    except Exception as e:
        logger.error(f"Error getting time: {e}")
        return "Unable to get the current time"


def tell_date() -> str:
    """
    Get the current date as a formatted string suitable for voice output.
    
    Returns:
        Current date as string (e.g., "Monday, November 29, 2025")
    """
    
    try:
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        logger.info(f"Current date: {current_date}")
        return current_date
    
    except Exception as e:
        logger.error(f"Error getting date: {e}")
        return "Unable to get the current date"


def tell_datetime() -> str:
    """
    Get both current date and time.
    
    Returns:
        Date and time combined (e.g., "It is Monday, November 29, 2025 at 3:45 PM")
    """
    
    try:
        date_str = datetime.now().strftime("%A, %B %d, %Y")
        time_str = datetime.now().strftime("%I:%M %p")
        result = f"It is {date_str} at {time_str}"
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting date and time: {e}")
        return "Unable to get the current date and time"


# ==================== APPLICATION LAUNCHING ====================

# Platform-specific application paths
APPLICATIONS = {
    'calculator': {
        'Darwin': '/Applications/Calculator.app',  # macOS
        'Windows': 'calc',  # Windows
        'Linux': 'gnome-calculator',  # Linux
    },
    'notepad': {
        'Darwin': '/Applications/TextEdit.app',  # macOS
        'Windows': 'notepad',  # Windows
        'Linux': 'gedit',  # Linux
    },
    'text editor': {
        'Darwin': '/Applications/TextEdit.app',  # macOS
        'Windows': 'notepad',  # Windows
        'Linux': 'gedit',  # Linux
    },
    'chrome': {
        'Darwin': '/Applications/Google Chrome.app',  # macOS
        'Windows': 'chrome',  # Windows
        'Linux': 'google-chrome',  # Linux
    },
    'firefox': {
        'Darwin': '/Applications/Firefox.app',  # macOS
        'Windows': 'firefox',  # Windows
        'Linux': 'firefox',  # Linux
    },
    'vscode': {
        'Darwin': '/Applications/Visual Studio Code.app',  # macOS
        'Windows': 'code',  # Windows
        'Linux': 'code',  # Linux
    },
    'terminal': {
        'Darwin': '/Applications/Utilities/Terminal.app',  # macOS
        'Windows': 'cmd',  # Windows
        'Linux': 'gnome-terminal',  # Linux
    },
    'music': {
        'Darwin': '/Applications/Music.app',  # macOS
        'Windows': 'wmplayer',  # Windows (Windows Media Player)
        'Linux': 'rhythmbox',  # Linux
    },
}


def open_application(app_name: str) -> bool:
    """
    Open an application on the system.
    
    Args:
        app_name: Name of the application to open (case-insensitive)
    
    Returns:
        True if successful, False otherwise
    """
    
    if not app_name or not isinstance(app_name, str):
        logger.error("Invalid application name")
        return False
    
    app_name_lower = app_name.lower().strip()
    system = platform.system()
    
    if app_name_lower not in APPLICATIONS:
        logger.error(f"Application '{app_name}' not found in available applications")
        logger.info(f"Available apps: {', '.join(APPLICATIONS.keys())}")
        return False
    
    app_path = APPLICATIONS[app_name_lower].get(system)
    
    if not app_path:
        logger.error(f"Application '{app_name}' not available for {system}")
        return False
    
    try:
        logger.info(f"Opening application: {app_name}")
        
        if system == 'Darwin':  # macOS
            subprocess.Popen(['open', app_path])
        elif system == 'Windows':
            subprocess.Popen(app_path)
        elif system == 'Linux':
            subprocess.Popen([app_path])
        
        return True
    
    except Exception as e:
        logger.error(f"Error opening application {app_name}: {e}")
        return False


def get_available_apps() -> List[str]:
    """
    Get list of available applications that can be opened.
    
    Returns:
        List of application names
    """
    return list(APPLICATIONS.keys())


def register_application(app_name: str, app_paths: Dict[str, str]) -> None:
    """
    Register a custom application for launching.
    
    Args:
        app_name: Name to register the app as
        app_paths: Dictionary with platform names as keys and paths as values
                   Example: {'Darwin': '/path/to/app.app', 'Windows': 'app.exe'}
    """
    
    try:
        APPLICATIONS[app_name.lower()] = app_paths
        logger.info(f"Registered application: {app_name}")
    
    except Exception as e:
        logger.error(f"Error registering application: {e}")


# ==================== UTILITY FUNCTIONS ====================

def get_system_info() -> Dict[str, str]:
    """
    Get basic system information.
    
    Returns:
        Dictionary with system details
    """
    
    try:
        system_name = platform.system()
        version = platform.version()
        processor = platform.processor()
        
        return {
            'system': system_name,
            'version': version,
            'processor': processor,
            'platform': platform.platform(),
        }
    
    except Exception as e:
        logger.error(f"Error getting system info: {e}")
        return {}


# ==================== SCREENSHOT ====================

def take_screenshot(save_to_desktop: bool = True) -> Optional[str]:
    """
    Take a screenshot of the current screen.
    
    Args:
        save_to_desktop: If True, saves to desktop with timestamp. If False, returns image object.
    
    Returns:
        Path to saved screenshot if successful, None otherwise
    """
    
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if save_to_desktop:
            # Get desktop path
            if platform.system() == 'Darwin':  # macOS
                desktop_path = os.path.expanduser('~/Desktop')
            elif platform.system() == 'Windows':
                desktop_path = os.path.expanduser('~/Desktop')
            else:  # Linux
                desktop_path = os.path.expanduser('~/Desktop')
            
            # Create filename with timestamp
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(desktop_path, filename)
            
            # Take screenshot
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            logger.info(f"Screenshot saved to: {filepath}")
            return filepath
        else:
            # Just take screenshot without saving
            screenshot = pyautogui.screenshot()
            logger.info("Screenshot captured")
            return screenshot
    
    except Exception as e:
        logger.error(f"Error taking screenshot: {e}")
        return None


# ==================== VOLUME CONTROL ====================

def get_system_volume() -> Optional[int]:
    """
    Get the current system volume percentage.
    
    Returns:
        Volume percentage (0-100), or None if unable to retrieve
    """
    
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            result = subprocess.run(
                ['osascript', '-e', 'output volume of (get volume settings)'],
                capture_output=True, text=True
            )
            if result.returncode == 0:
                volume = int(result.stdout.strip())
                logger.info(f"Current volume: {volume}%")
                return volume
        
        elif system == 'Windows':
            # Windows volume control (simplified)
            try:
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, 1, None)
                volume = interface.GetMasterVolumeLevelScalar() * 100
                logger.info(f"Current volume: {int(volume)}%")
                return int(volume)
            except:
                logger.warning("Could not get Windows volume (pycaw not installed)")
                return None
        
        else:  # Linux
            result = subprocess.run(
                ['pactl', 'get-sink-volume', '@DEFAULT_SINK@'],
                capture_output=True, text=True
            )
            if result.returncode == 0:
                # Parse output like "Volume: front-left: 65536 / 100% / -0.00 dB"
                import re
                match = re.search(r'(\d+)%', result.stdout)
                if match:
                    volume = int(match.group(1))
                    logger.info(f"Current volume: {volume}%")
                    return volume
        
        return None
    
    except Exception as e:
        logger.error(f"Error getting volume: {e}")
        return None


def set_system_volume(volume: int) -> bool:
    """
    Set the system volume to a specific percentage.
    
    Args:
        volume: Volume level (0-100)
    
    Returns:
        True if successful, False otherwise
    """
    
    if not isinstance(volume, int) or volume < 0 or volume > 100:
        logger.error(f"Invalid volume: {volume}. Must be between 0 and 100")
        return False
    
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            subprocess.run(
                ['osascript', '-e', f'set volume output volume {volume}'],
                check=True
            )
            logger.info(f"Volume set to {volume}%")
            return True
        
        elif system == 'Windows':
            try:
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, 1, None)
                volume_level = volume / 100.0
                interface.SetMasterVolumeLevelScalar(volume_level, None)
                logger.info(f"Volume set to {volume}%")
                return True
            except:
                logger.warning("Could not set Windows volume (pycaw not installed)")
                return False
        
        else:  # Linux
            subprocess.run(
                ['pactl', 'set-sink-volume', '@DEFAULT_SINK@', f'{volume}%'],
                check=True
            )
            logger.info(f"Volume set to {volume}%")
            return True
    
    except Exception as e:
        logger.error(f"Error setting volume: {e}")
        return False


def mute_volume() -> bool:
    """
    Mute the system volume.
    
    Returns:
        True if successful, False otherwise
    """
    
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            subprocess.run(
                ['osascript', '-e', 'set volume output muted true'],
                check=True
            )
            logger.info("Volume muted")
            return True
        
        elif system == 'Windows':
            try:
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, 1, None)
                interface.SetMute(1, None)
                logger.info("Volume muted")
                return True
            except:
                logger.warning("Could not mute Windows volume")
                return False
        
        else:  # Linux
            subprocess.run(
                ['pactl', 'set-sink-mute', '@DEFAULT_SINK@', 'true'],
                check=True
            )
            logger.info("Volume muted")
            return True
    
    except Exception as e:
        logger.error(f"Error muting volume: {e}")
        return False


def unmute_volume() -> bool:
    """
    Unmute the system volume.
    
    Returns:
        True if successful, False otherwise
    """
    
    try:
        system = platform.system()
        
        if system == 'Darwin':  # macOS
            subprocess.run(
                ['osascript', '-e', 'set volume output muted false'],
                check=True
            )
            logger.info("Volume unmuted")
            return True
        
        elif system == 'Windows':
            try:
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, 1, None)
                interface.SetMute(0, None)
                logger.info("Volume unmuted")
                return True
            except:
                logger.warning("Could not unmute Windows volume")
                return False
        
        else:  # Linux
            subprocess.run(
                ['pactl', 'set-sink-mute', '@DEFAULT_SINK@', 'false'],
                check=True
            )
            logger.info("Volume unmuted")
            return True
    
    except Exception as e:
        logger.error(f"Error unmuting volume: {e}")
        return False


def increase_volume(amount: int = 10) -> bool:
    """
    Increase system volume by a specific amount.
    
    Args:
        amount: Amount to increase (default: 10%)
    
    Returns:
        True if successful, False otherwise
    """
    
    current = get_system_volume()
    if current is not None:
        new_volume = min(100, current + amount)
        return set_system_volume(new_volume)
    return False


def decrease_volume(amount: int = 10) -> bool:
    """
    Decrease system volume by a specific amount.
    
    Args:
        amount: Amount to decrease (default: 10%)
    
    Returns:
        True if successful, False otherwise
    """
    
    current = get_system_volume()
    if current is not None:
        new_volume = max(0, current - amount)
        return set_system_volume(new_volume)
    return False


# ==================== SYSTEM INFO ====================

def get_battery_info() -> Optional[str]:
    """
    Get battery information including percentage and status.
    
    Returns:
        Battery info as formatted string (e.g., "Battery: 75% - Plugged in")
        or None if battery not available
    """
    
    try:
        battery = psutil.sensors_battery()
        
        if battery is None:
            logger.warning("No battery found (desktop computer)")
            return "This computer doesn't have a battery"
        
        percent = battery.percent
        is_plugged = battery.power_plugged
        time_left = battery.secsleft
        
        # Format status
        if is_plugged:
            status = "Plugged in"
        else:
            if time_left == psutil.POWER_TIME_UNLIMITED:
                status = "Charging"
            elif time_left == psutil.POWER_TIME_UNKNOWN:
                status = "Battery"
            else:
                hours = int(time_left // 3600)
                minutes = int((time_left % 3600) // 60)
                status = f"Battery - {hours}h {minutes}m remaining"
        
        result = f"Battery: {percent}% - {status}"
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting battery info: {e}")
        return None


def get_cpu_info() -> str:
    """
    Get CPU usage information.
    
    Returns:
        CPU info as formatted string
    """
    
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        result = f"CPU usage: {cpu_percent}% (cores: {cpu_count})"
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting CPU info: {e}")
        return "Unable to get CPU information"


def get_memory_info() -> str:
    """
    Get memory (RAM) usage information.
    
    Returns:
        Memory info as formatted string
    """
    
    try:
        memory = psutil.virtual_memory()
        total_gb = memory.total / (1024 ** 3)
        used_gb = memory.used / (1024 ** 3)
        percent = memory.percent
        result = f"Memory: {used_gb:.1f}GB / {total_gb:.1f}GB ({percent}%)"
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting memory info: {e}")
        return "Unable to get memory information"


def get_disk_info(path: str = "/") -> str:
    """
    Get disk usage information.
    
    Args:
        path: Disk path to check (default: root)
    
    Returns:
        Disk info as formatted string
    """
    
    try:
        disk = psutil.disk_usage(path)
        total_gb = disk.total / (1024 ** 3)
        used_gb = disk.used / (1024 ** 3)
        free_gb = disk.free / (1024 ** 3)
        percent = disk.percent
        result = f"Disk: {used_gb:.1f}GB / {total_gb:.1f}GB used ({percent}%) - {free_gb:.1f}GB free"
        logger.info(result)
        return result
    
    except Exception as e:
        logger.error(f"Error getting disk info: {e}")
        return "Unable to get disk information"


def get_full_system_info() -> Dict[str, str]:
    """
    Get comprehensive system information.
    
    Returns:
        Dictionary with all system info
    """
    
    try:
        info = {
            'system': platform.system(),
            'version': platform.version(),
            'processor': platform.processor(),
            'battery': get_battery_info() or "N/A",
            'cpu': get_cpu_info(),
            'memory': get_memory_info(),
            'disk': get_disk_info(),
        }
        return info
    
    except Exception as e:
        logger.error(f"Error getting full system info: {e}")
        return {}


if __name__ == "__main__":
    """
    Test the skills module directly.
    """
    
    # Configure logging for testing
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("=== MIND Skills Module Test ===\n")
    
    # Test 1: Time and Date
    print("Test 1: Time and Date Functions")
    print("-" * 50)
    print(f"Time: {tell_time()}")
    print(f"Date: {tell_date()}")
    print(f"DateTime: {tell_datetime()}\n")
    
    # Test 2: Available Applications
    print("Test 2: Available Applications")
    print("-" * 50)
    apps = get_available_apps()
    print(f"Available apps: {', '.join(apps)}\n")
    
    # Test 3: System Information
    print("Test 3: System Information")
    print("-" * 50)
    sys_info = get_system_info()
    for key, value in sys_info.items():
        print(f"{key}: {value}")
    print()
    
    # Test 4: Battery Info
    print("Test 4: Battery Information")
    print("-" * 50)
    print(f"{get_battery_info()}\n")
    
    # Test 5: CPU, Memory, and Disk Info
    print("Test 5: CPU, Memory, and Disk Information")
    print("-" * 50)
    print(f"{get_cpu_info()}")
    print(f"{get_memory_info()}")
    print(f"{get_disk_info()}\n")
    
    # Test 6: Volume Control
    print("Test 6: Volume Control")
    print("-" * 50)
    current_vol = get_system_volume()
    if current_vol is not None:
        print(f"Current volume: {current_vol}%")
        print("(Volume control tests commented - uncomment to run)")
        # set_system_volume(50)
        # print(f"Set volume to 50%")
        # mute_volume()
        # print(f"Muted")
        # unmute_volume()
        # print(f"Unmuted")
    else:
        print("Volume control not available on this system\n")
    
    # Test 7: Screenshot
    print("Test 7: Screenshot")
    print("-" * 50)
    print("(Screenshot test commented - uncomment to run)")
    # screenshot_path = take_screenshot()
    # if screenshot_path:
    #     print(f"Screenshot saved to: {screenshot_path}\n")
    # else:
    #     print("Failed to take screenshot\n")
    
    # Test 8: Website URLs
    print("Test 8: Website Opening (commented out by default)")
    print("-" * 50)
    print("Uncomment the lines below to test website opening:")
    print("# open_website('github.com')")
    print("# open_google('machine learning')")
    print("# open_youtube('python tutorial')")
    print("# open_stackoverflow()")
    print()
    
    # Test 9: Application Launching (commented out by default)
    print("Test 9: Application Launching (commented out by default)")
    print("-" * 50)
    print("Uncomment the lines below to test opening applications:")
    print("# open_application('calculator')")
    print("# open_application('notepad')")
    print("# open_application('terminal')")
    print()
    
    # Test 10: Custom Application Registration
    print("Test 10: Custom Application Registration")
    print("-" * 50)
    register_application('myapp', {
        'Darwin': '/Applications/MyApp.app',
        'Windows': 'myapp.exe',
        'Linux': 'myapp'
    })
    print("✓ Custom app 'myapp' registered")
    print(f"Available apps now: {len(get_available_apps())} total\n")
    
    print("Tests completed!")
