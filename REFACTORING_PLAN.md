# CyberMind & MIND Refactoring Analysis & Plan

**Date**: May 15, 2026  
**Project**: AI_Mind01 (MIND Voice Assistant)  
**Goal**: Reduce codebase, improve testability, reduce coupling  

## 📊 Current Codebase Metrics

- **Total Python Files**: 8 main modules + tests
- **Total Lines of Code**: ~3,500 (estimated)
- **Code Duplication**: High (~240 lines of reducible code)
- **Unused Functions**: ~15 functions never called
- **Coupling Level**: High (main.py imports from 5+ modules directly)
- **Test Coverage**: ~5% (minimal)

---

## 🔍 UNUSED FUNCTIONS IDENTIFIED

### Tier 1: Never Used (Safe to Remove or Deprecate)
```
skills.py:
  ✗ open_youtube()           - defined but never called
  ✗ open_github()            - defined but never called
  ✗ open_stackoverflow()     - defined but never called
  ✗ set_volume()             - defined but never used in main flow
  ✗ get_battery_info()       - defined but never used
  ✗ lock_screen()            - defined but never used
  ✗ open_calculator()        - referenced in function_definitions but never executed

brain.py:
  ✗ think_with_context()     - defined but not used anywhere
  ✗ set_model()              - partially defined, never used

ears.py:
  ✗ listen_continuous()      - defined but not used in main flows

voice.py:
  ✗ speak_async()            - async variant not used

function_definitions.py:
  ✗ execute_function()       - defined but no LLM calling it
```

**Impact**: ~240 lines of code that could be archived or removed

### Tier 2: Rarely Used (Low Priority)
```
wake_word.py:
  ⚠️ WakeWordDetector is disabled by default in main_with_gui.py
  ⚠️ listen_continuously() has high error handling but minimal use

gui.py:
  ⚠️ MINDGUI (old version) - superseded by ModernMINDGUI in gui_v2.py
```

---

## 🔗 COUPLING ANALYSIS

### High Coupling Points

**1. main.py Imports (Blast Radius: High)**
```python
from ears import listen
from brain import BrainConfig, initialize_brain, think
from voice import speak
from skills import (
    tell_time, tell_date, open_website, open_google, 
    get_system_info, take_screenshot, tell_datetime
)
from wake_word import WakeWordDetector
```
**Issue**: Direct imports create tight coupling. Change in any module breaks main.py.

**2. GUI Imports (main_with_gui.py)**
```python
from gui_v2 import ModernMINDGUI
from main import MIND
from wake_word import WakeWordDetector
```
**Issue**: ModernMINDGUI tightly coupled to MIND class.

**3. Skills Module Dependencies**
```python
# Each skill function uses individual imports:
import webbrowser
import subprocess
import platform
import logging
import os
import pyautogui
import psutil
```
**Issue**: Scattered imports across functions, no central registry.

---

## 📁 CODE DUPLICATION IDENTIFIED

### 1. Website Opening Pattern (~80 lines)
**Found in**:
- `open_website()` - base function
- `open_google()` - adds search query encoding
- `open_youtube()` - adds search query encoding
- `open_github()` - adds username logic
- `open_stackoverflow()` - wraps open_website()

**Duplication**:
```python
# Pattern repeated 4 times:
try:
    if query:
        search_query = query.replace(" ", "+")
        url = f"https://www.{service}.com/search?q={search_query}"
    else:
        url = f"https://www.{service}.com"
    webbrowser.open(url)
    return True
except Exception as e:
    logger.error(f"Error opening {service}: {e}")
    return False
```

**Opportunity**: Create `open_url_service()` generic function

### 2. Time/Date Formatting (~60 lines)
**Found in**:
- `tell_time()` - "3:45 PM" format
- `tell_date()` - "Monday, November 29, 2025" format
- `tell_datetime()` - combination of both
- `_demo_response()` in brain.py - duplicates date/time logic

**Duplication**:
```python
# Repeated:
current_time = datetime.now().strftime("%I:%M %p")
current_date = datetime.now().strftime("%A, %B %d, %Y")
```

**Opportunity**: Create `datetime_helpers.py` module

### 3. Error Handling & Logging (~50 lines)
**Pattern repeated throughout**:
```python
try:
    logger.info(f"Doing action: {input}")
    # ... code ...
    logger.info(f"Success: {output}")
    return True/result
except Exception as e:
    logger.error(f"Error during action: {e}")
    return False/None
```

**Opportunity**: Create decorator `@safe_execution(action_name)` for DRY error handling

### 4. Skill Message Formatting (~40 lines)
**In function_definitions.py**:
```python
elif function_name == "get_current_time":
    result = skills.tell_time()
elif function_name == "get_current_date":
    result = skills.tell_date()
# ... repeated pattern for many skills
result = f"{'Opened' if success else 'Failed to open'} website: {url}"
```

**Opportunity**: Create mapping-based skill execution registry

---

## 🏗️ REFACTORING PLAN

### Phase 1: Extract Common Utilities (~2 hours)

**Create `utils/datetime_helpers.py`**
- `format_time()` → "3:45 PM"
- `format_date()` → "Monday, November 29, 2025"
- `format_datetime()` → combined

**Create `utils/web_utils.py`**
- `open_url_service(service, query)` → generic URL opener
- Replace 4 separate functions with 1 configurable function
- Configuration dict: `SERVICES = {"google": {...}, "youtube": {...}, ...}`

**Create `utils/error_handlers.py`**
- `@safe_execution(action_name)` decorator
- Common try/except/log/return pattern
- Reduces ~50 lines of repetition

### Phase 2: Reduce Coupling (~3 hours)

**Create `core/skill_registry.py`**
- Maps skill names to functions
- Decouples function_definitions.py from skills module
- Allows plugin architecture for new skills

**Create `core/dependency_injector.py`**
- Dependency injection for MIND class
- Reduces direct imports in main.py
- Makes testing easier

**Refactor main.py**
- Use dependency injection instead of direct imports
- Reduces coupling from 5+ modules to 1-2

### Phase 3: Archive Unused Code (~1 hour)

**Create `archived/unused_skills.py`**
- Move: `open_youtube()`, `open_github()`, `open_stackoverflow()`, `lock_screen()`, `set_volume()`, `get_battery_info()`
- Keep implementations but mark as archived
- Document why they're not used
- Easy to restore if needed

**Create `archived/experimental.py`**
- Move: `think_with_context()`, `listen_continuous()`, `speak_async()`
- These are experimental features not ready for production

### Phase 4: Add Tests (~4 hours)

**Create `tests/test_skills.py`**
- Unit tests for: `tell_time()`, `tell_date()`, `get_system_info()`, `take_screenshot()`
- Mock external dependencies (webbrowser, pyautogui)
- ~50 lines of tests, 80%+ coverage for critical functions

**Create `tests/test_brain.py`**
- Test `think()` with mock OpenAI client
- Test `_demo_response()` with various prompts
- Test fallback behavior when API unavailable

**Create `tests/test_mind_orchestration.py`**
- Integration test: listen → think → speak pipeline
- Mock all I/O (microphone, LLM, speaker)
- Verify execution order and error handling

**Create `tests/conftest.py`**
- Pytest fixtures
- Mock MIND, skills, LLM client
- Test data

---

## 📊 Expected Improvements

| Metric | Before | After | Reduction |
|--------|--------|-------|-----------|
| Unused Functions | 15 | 0 (archived) | 100% |
| Code Duplication | 240 lines | ~50 lines | 79% |
| Coupling (import depth) | 5+ modules | 2 modules | 60% |
| Test Coverage | 5% | 70%+ | 14x improvement |
| Time to Add New Skill | 20 mins | 5 mins | 75% faster |
| Lines of Code | 3,500 | ~3,100 | 11% reduction |

---

## 🚀 Implementation Order

1. **Week 1**: Extract utilities (Phase 1)
   - Create utils module structure
   - Extract date/time helpers
   - Extract web utilities
   - Extract error handlers

2. **Week 1-2**: Reduce coupling (Phase 2)
   - Create skill registry
   - Create dependency injector
   - Refactor main.py
   - Test manually

3. **Week 2**: Archive unused (Phase 3)
   - Create archived module
   - Move unused functions
   - Clean up imports
   - Update documentation

4. **Week 2-3**: Add tests (Phase 4)
   - Create test suite
   - Write unit tests
   - Write integration tests
   - Achieve 70%+ coverage

---

## 📋 Success Criteria

✅ All 15 unused functions either archived or removed  
✅ Reduce duplication from 240 lines to <50 lines  
✅ Reduce import depth in main modules from 5+ to 2-3  
✅ Create 50+ lines of unit/integration tests  
✅ All tests pass  
✅ Code execution time unchanged (no regression)  
✅ Easy to add new skills in <5 minutes  

---

## 🔄 Files to Modify

### Create (New)
- `utils/__init__.py`
- `utils/datetime_helpers.py` (~40 lines)
- `utils/web_utils.py` (~60 lines)
- `utils/error_handlers.py` (~50 lines)
- `core/__init__.py`
- `core/skill_registry.py` (~80 lines)
- `core/dependency_injector.py` (~60 lines)
- `archived/__init__.py`
- `archived/unused_skills.py` (~200 lines)
- `archived/experimental.py` (~80 lines)
- `tests/__init__.py`
- `tests/conftest.py` (~100 lines)
- `tests/test_skills.py` (~150 lines)
- `tests/test_brain.py` (~100 lines)
- `tests/test_mind_orchestration.py` (~150 lines)

### Modify (Existing)
- `skills.py` - Remove 240 lines, reduce to ~200 lines (70% reduction)
- `brain.py` - Remove experimental functions
- `main.py` - Replace imports with dependency injection
- `function_definitions.py` - Use skill registry
- `requirements.txt` - Add pytest, pytest-mock

### Remove (Superseded)
- `gui.py` - Superseded by gui_v2.py (keep as backup)

---

## ⏱️ Estimated Timeline

- **Analysis**: ✅ Complete (this document)
- **Phase 1 (Utilities)**: 2-3 hours
- **Phase 2 (Coupling)**: 2-3 hours
- **Phase 3 (Archiving)**: 1-2 hours
- **Phase 4 (Testing)**: 3-4 hours
- **Integration & QA**: 1-2 hours

**Total**: 10-14 hours of work

---

## 🎯 Next Steps

1. Review this plan with team
2. Create backup of current codebase
3. Start Phase 1: Extract utilities
4. Test each phase before moving to next
5. Run manual tests frequently
6. Add CI/CD if not already present

---

**Prepared by**: AI Assistant  
**Status**: Ready for Implementation  
**Priority**: Medium (improves maintainability, doesn't add new features)
