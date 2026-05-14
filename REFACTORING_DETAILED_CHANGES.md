# Refactoring Action Plan: Detailed Changes

This document outlines the exact changes needed to refactor existing modules to use the new utilities.

---

## 1. SKILLS.PY REFACTORING

### Current State
- **Lines**: 300+ (many duplicates)
- **Functions**: 40+ skills
- **Issues**: 
  - 4 web functions with repeated URL encoding
  - 3 time functions with repeated datetime formatting
  - 60+ lines of archived unused functions
  - Repeated error handling patterns

### Required Changes

#### 1a. Replace time functions with imports

**Remove these functions**:
```python
def tell_time() -> str:      # ~12 lines
def tell_date() -> str:       # ~12 lines  
def tell_datetime() -> str:   # ~15 lines
```

**Add at top of file**:
```python
from utils.datetime_helpers import (
    format_time,
    format_date,
    format_datetime,
)
```

**Create thin wrappers** (optional, for backward compatibility):
```python
def tell_time() -> str:
    """Get the current time."""
    return format_time()

def tell_date() -> str:
    """Get the current date."""
    return format_date()

def tell_datetime() -> str:
    """Get the current date and time."""
    return format_datetime()
```

**Lines saved**: 39 lines (directly, plus error handling)

#### 1b. Replace web functions with imports

**Remove these functions**:
```python
def open_website(url: str) -> bool:  # ~15 lines
def open_google(query: str = "") -> bool:  # ~15 lines
def open_youtube(query: str = "") -> bool:  # ~15 lines
def open_github(username: str = "") -> bool:  # ~15 lines
def open_stackoverflow() -> bool:  # ~3 lines
```

**Add at top of file**:
```python
from utils.web_utils import (
    open_url_direct,
    open_url_service,
    open_google,
    open_youtube,
    open_github,
    open_stackoverflow,
)
```

**Lines saved**: 63 lines of duplicated logic (80% reduction)

#### 1c. Remove archived functions

**Delete entire section** (~200 lines):
```python
# ==================== APPLICATION LAUNCHING ====================
def open_calculator() -> bool: ...
def open_file_manager() -> bool: ...
def open_terminal() -> bool: ...
def open_notepad() -> bool: ...
```

These are already in `archived/unused_skills.py`

**Lines saved**: 200+ lines

#### 1d. Replace error handling with decorator

**Before** (typical pattern):
```python
def get_system_info() -> Dict:
    try:
        logger.info("Getting system info...")
        memory = psutil.virtual_memory()
        cpu = psutil.cpu_percent()
        disk = psutil.disk_usage('/')
        result = {
            'memory': f"{memory.percent}%",
            'cpu': f"{cpu}%",
            'disk': f"{disk.percent}%"
        }
        logger.info("System info retrieved")
        return result
    except Exception as e:
        logger.error(f"Error getting system info: {e}")
        return None
```

**After**:
```python
from utils.error_handlers import safe_execution

@safe_execution("retrieving system information", default_return=None)
def get_system_info() -> Dict:
    memory = psutil.virtual_memory()
    cpu = psutil.cpu_percent()
    disk = psutil.disk_usage('/')
    return {
        'memory': f"{memory.percent}%",
        'cpu': f"{cpu}%",
        'disk': f"{disk.percent}%"
    }
```

**Lines saved**: ~40 lines of error handling boilerplate

### Final skills.py Structure

```python
"""Skills Module - Refactored Version"""

import webbrowser
import subprocess
import platform
import logging
import os
import pyautogui
import psutil
from datetime import datetime
from typing import Optional, List, Dict

from utils.datetime_helpers import (
    format_time, format_date, format_datetime
)
from utils.web_utils import (
    open_url_direct, open_url_service,
    open_google, open_youtube, open_github, open_stackoverflow
)
from utils.error_handlers import safe_execution

logger = logging.getLogger(__name__)

# ==================== TIME & DATE ====================
def tell_time() -> str:
    return format_time()

def tell_date() -> str:
    return format_date()

def tell_datetime() -> str:
    return format_datetime()

# ==================== WEB BROWSING ====================
# (use directly from utils.web_utils via imports)

# ==================== SYSTEM SKILLS ====================
@safe_execution("taking screenshot", default_return=None)
def take_screenshot() -> Optional[str]:
    # ... implementation

@safe_execution("retrieving system information", default_return=None)
def get_system_info() -> Optional[Dict]:
    # ... implementation

# ... etc
```

### Expected Result
- **Lines**: 300+ → ~150 lines (50% reduction)
- **Complexity**: Reduced
- **Maintainability**: Improved
- **Testability**: Much better (utilities are tested separately)

---

## 2. BRAIN.PY REFACTORING

### Current State
- **Lines**: 220+
- **Issues**:
  - Duplicate datetime logic in `_demo_response()`
  - Repeated error logging patterns
  - Multiple places doing strftime()

### Required Changes

#### 2a. Replace time/date in _demo_response()

**Before**:
```python
def _demo_response(prompt: str) -> str:
    prompt_lower = prompt.lower()
    
    if any(word in prompt_lower for word in ["time", "what's the time"]):
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
    
    if any(word in prompt_lower for word in ["date", "what's the date"]):
        from datetime import datetime
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today's date is {current_date}."
    
    # ...
```

**After**:
```python
from utils.datetime_helpers import format_time, format_date

def _demo_response(prompt: str) -> str:
    prompt_lower = prompt.lower()
    
    if any(word in prompt_lower for word in ["time", "what's the time"]):
        return f"The current time is {format_time()}."
    
    if any(word in prompt_lower for word in ["date", "what's the date"]):
        return f"Today's date is {format_date()}."
    
    # ...
```

**Lines saved**: ~20 lines

#### 2b. Add error handler decorator to main functions

**Before**:
```python
def think(prompt: str, ...) -> Optional[str]:
    if not prompt or not isinstance(prompt, str):
        logger.error("Invalid prompt: must be a non-empty string")
        raise ValueError("Prompt must be a non-empty string")
    
    config = BrainConfig()
    # ... more code
```

**After** (optional - only if error handling is to be simplified):
```python
def think(prompt: str, ...) -> Optional[str]:
    if not prompt or not isinstance(prompt, str):
        raise ValueError("Prompt must be a non-empty string")
    
    # ... (errors during API calls are already handled)
```

### Expected Result
- **Lines**: 220 → ~200 lines (9% reduction)
- **Maintainability**: Improved (shared datetime utilities)
- **Bug reduction**: Single source of truth for date/time formatting

---

## 3. FUNCTION_DEFINITIONS.PY REFACTORING

### Current State
- **Lines**: 220+
- **Issues**:
  - Hardcoded function definitions (not using registry)
  - Manual function routing in `execute_function()`
  - Duplicates function definitions from skills.py

### Optional Refactoring

**NOTE**: This is a more advanced refactoring. Current implementation works fine. Only recommended if:
1. Need to support dynamic skill registration
2. Plan to add/remove skills frequently
3. Want plugin architecture

### If Refactoring:

#### Create new version using SkillRegistry

```python
"""Function Definitions - Using Skill Registry"""

from core.skill_registry import get_registry
import skills
import logging

logger = logging.getLogger(__name__)

def register_all_skills():
    """Register all available skills."""
    registry = get_registry()
    
    # Time skills
    registry.register('get_current_time', skills.tell_time, 
        "Get the current time")
    registry.register('get_current_date', skills.tell_date,
        "Get the current date")
    # ... etc
```

### Expected Result
- **Lines**: 220 → ~80 lines (64% reduction)
- **Flexibility**: High (easy to add/remove skills)
- **Maintainability**: Improved (single registration point)

---

## 4. MAIN.PY REFACTORING (Optional)

### Current State
```python
from ears import listen
from brain import BrainConfig, initialize_brain, think
from voice import speak
from skills import (tell_time, tell_date, open_website, ...)
from wake_word import WakeWordDetector
```

### Optional Refactoring: Use Dependency Injection

**Before**:
```python
# Multiple imports at top
from ears import listen
from brain import initialize_brain, think
from voice import speak
# ...
```

**After**:
```python
# Single import of DI container
from core import register_dependency, get_dependency

# Setup dependencies once
def setup_dependencies():
    register_dependency('listen', listen)
    register_dependency('think', think)
    # ...
```

### Note
- Current approach works fine
- DI refactoring is optional and mainly for advanced use cases
- Main benefit: easier mocking in tests

---

## 5. REQUIREMENTS.TXT UPDATES

### Add Test Dependencies

**Current (likely)**:
```
openai
customtkinter
SpeechRecognition
pyttsx3
python-dotenv
pyautogui
psutil
```

**Add**:
```
pytest>=7.0
pytest-mock>=3.0
```

### Updated file
```
openai
customtkinter
SpeechRecognition
pyttsx3
python-dotenv
pyautogui
psutil
pytest>=7.0
pytest-mock>=3.0
```

---

## IMPLEMENTATION CHECKLIST

- [ ] **Backup current code** (git commit or manual backup)
- [ ] **Run current tests** to establish baseline
- [ ] **Refactor skills.py**
  - [ ] Add imports from utils
  - [ ] Remove time/web functions
  - [ ] Remove archived functions
  - [ ] Add @safe_execution decorator to critical functions
- [ ] **Refactor brain.py**
  - [ ] Add imports from utils.datetime_helpers
  - [ ] Update _demo_response() function
- [ ] **Update requirements.txt**
  - [ ] Add pytest and pytest-mock
- [ ] **Test changes**
  - [ ] Run: `pytest tests/ -v`
  - [ ] Verify all 40+ tests pass
  - [ ] Manual functionality test
- [ ] **Update documentation**
  - [ ] Update QUICK_START.md if needed
  - [ ] Update FUNCTION_CALLING_GUIDE.md
- [ ] **Final verification**
  - [ ] Run main.py in voice-only mode
  - [ ] Run main_with_gui.py with GUI
  - [ ] Test core MIND loop (Listen → Think → Speak → Act)

---

## ESTIMATED TIME

- **Phase 1 (Extract Utilities)**: ✅ DONE (2 hours)
- **Phase 2 (Reduce Coupling)**: ✅ DONE (2 hours)
- **Phase 3 (Archive Unused)**: ✅ DONE (1 hour)
- **Phase 4 (Refactor Existing)**:
  - [ ] Refactor skills.py: 1.5 hours
  - [ ] Refactor brain.py: 0.5 hours
  - [ ] Update requirements: 0.25 hours
  - [ ] Testing & verification: 1 hour
  - **Subtotal**: 3.25 hours

- **Total Remaining**: 3-4 hours

---

**Next**: Wait for confirmation to proceed with refactoring existing modules.
