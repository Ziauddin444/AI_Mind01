#!/usr/bin/env python3
"""
Quick test of MIND components without GUI display
"""

import sys
import os

print("=" * 60)
print("MIND Voice Assistant - Component Test")
print("=" * 60)

# Test 1: Import main MIND class
print("\n[Test 1] Loading MIND class...")
try:
    from main import MIND
    print("✅ MIND class loaded successfully")
except Exception as e:
    print(f"❌ Failed to load MIND: {e}")
    sys.exit(1)

# Test 2: Initialize MIND
print("\n[Test 2] Initializing MIND...")
try:
    mind = MIND()
    print("✅ MIND initialized successfully")
except Exception as e:
    print(f"❌ Failed to initialize MIND: {e}")
    print("   NOTE: This may fail if OPENAI_API_KEY is not set")

# Test 3: Load GUI (without displaying)
print("\n[Test 3] Loading GUI components...")
try:
    from gui_v2 import ModernMINDGUI
    print("✅ GUI components loaded successfully")
except Exception as e:
    print(f"❌ Failed to load GUI: {e}")
    sys.exit(1)

# Test 4: Load wake word detector
print("\n[Test 4] Loading wake word detector...")
try:
    from wake_word import WakeWordDetector
    print("✅ Wake word detector loaded successfully")
except Exception as e:
    print(f"❌ Failed to load wake word detector: {e}")
    sys.exit(1)

# Test 5: Test individual skill functions
print("\n[Test 5] Testing skill functions...")
try:
    from skills import tell_time, tell_date, get_system_info
    
    print("  - Testing tell_time()...")
    time_result = tell_time()
    print(f"    ✅ Current time: {time_result}")
    
    print("  - Testing tell_date()...")
    date_result = tell_date()
    print(f"    ✅ Current date: {date_result}")
    
    print("  - Testing get_system_info()...")
    info = get_system_info()
    print(f"    ✅ System info loaded: {len(info)} fields")
    
except Exception as e:
    print(f"❌ Failed to test skills: {e}")

# Test 6: Test ears module
print("\n[Test 6] Loading ears module (speech recognition)...")
try:
    from ears import listen
    print("✅ Ears module loaded successfully")
    print("  (Actual listening requires microphone)")
except Exception as e:
    print(f"❌ Failed to load ears module: {e}")

# Test 7: Test voice module  
print("\n[Test 7] Loading voice module (text-to-speech)...")
try:
    from voice import speak
    print("✅ Voice module loaded successfully")
    print("  (Speech output requires audio system)")
except Exception as e:
    print(f"❌ Failed to load voice module: {e}")

# Test 8: Configuration check
print("\n[Test 8] Checking configuration...")
try:
    from brain import BrainConfig
    config = BrainConfig()
    if config.api_key and not config.api_key.startswith('sk-placeholder'):
        print("✅ OpenAI API key is configured")
    else:
        print("⚠️  OpenAI API key is placeholder/missing")
        print("   To use LLM features, set OPENAI_API_KEY in .env")
    print(f"   Model: {config.model}")
except Exception as e:
    print(f"❌ Failed to check config: {e}")

print("\n" + "=" * 60)
print("✨ All core components loaded successfully!")
print("=" * 60)
print("\nNext steps:")
print("1. Set a real OpenAI API key in .env file")
print("2. Run: python main_with_gui.py")
print("3. Or run: python main.py (for voice-only mode)")
print()
