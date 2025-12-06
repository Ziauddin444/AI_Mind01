# MIND Voice Assistant - Troubleshooting & Setup Guide

## ✅ What's Fixed

The MIND voice assistant is now fully operational! Here's what was resolved:

### 1. **OpenAI API Compatibility (v2.x)**
   - ❌ Old code used: `openai.ChatCompletion.create()`
   - ✅ Now uses: `client.chat.completions.create()`
   - ❌ Old exception handling: `openai.error.APIError`
   - ✅ Now uses: `openai.APIError`

### 2. **Missing Main Module**
   - Created `main.py` with the `MIND` class
   - Integrates: listen (ears.py), think (brain.py), speak (voice.py), act (skills.py)

### 3. **Demo Mode**
   - Without a valid API key, MIND enters **DEMO MODE**
   - Provides intelligent local responses for:
     - Time and date queries
     - Simple math
     - Jokes and greetings
     - System info
   - Full AI responses work when you add a valid OpenAI API key

### 4. **Missing Dependencies**
   - ✅ Installed: `customtkinter` for the GUI

## 🎮 How to Use MIND

### **Option 1: GUI Mode (Recommended)**
```bash
cd "/Users/ziauddin/minid 2"
source .venv/bin/activate
python main_with_gui.py
```

A window will open with:
- Chat display showing your messages and MIND's responses
- "Speak" button to start listening
- "Stop" button to stop listening
- Real-time status updates (Listening, Thinking, Ready)

### **Option 2: Voice-Only Mode**
```bash
cd "/Users/ziauddin/minid 2"
source .venv/bin/activate
python main.py
```

The terminal will:
1. Listen for your voice command
2. Convert to text
3. Process the command
4. Speak the response
5. Wait for the next command

### **Option 3: Testing Mode**
```bash
python -c "
from main import MIND
mind = MIND()
print('Testing...')
print(mind.think('What time is it?'))
print(mind.act('What is the date?'))
"
```

## 🔧 Commands You Can Try

The system recognizes these types of commands:

### **Time & Date**
- "What time is it?"
- "Tell me the date"
- "What's today?"

### **System Info**
- "Get system information"
- "Show battery status"
- "How much memory?"
- "Check CPU usage"

### **Actions (when skills are available)**
- "Open Google"
- "Search for Python"
- "Take a screenshot"
- "Tell me a joke"

### **Exit Commands**
- "Exit"
- "Quit"
- "Goodbye"
- "Sleep"

## 🔑 Setting Up Your OpenAI API Key

To use the full AI capabilities:

1. Get a free API key from [OpenAI](https://platform.openai.com/api-keys)
2. Edit `/Users/ziauddin/minid 2/.env`
3. Replace the placeholder:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```
4. Restart MIND

Without a key, MIND still works in DEMO MODE with local responses.

## ❌ Common Issues & Fixes

### **Issue: "ModuleNotFoundError: No module named 'customtkinter'"**
**Fix:**
```bash
cd "/Users/ziauddin/minid 2"
.venv/bin/pip install customtkinter
```

### **Issue: "Authentication failed: Invalid API key"**
**Reason:** The key in `.env` is a placeholder or invalid
**Fix:** 
- Get a real key from https://platform.openai.com/api-keys
- Update `.env` file with the real key
- OR continue using DEMO MODE (still works!)

### **Issue: Microphone not working**
**Fix:**
```bash
# Check microphone permissions on macOS
System Preferences → Security & Privacy → Microphone
# Add Terminal to allowed apps
```

### **Issue: "No audio input detected"**
**Reason:** Microphone may not be connected or selected
**Fix:**
- Check if microphone is connected
- Test with: `python -c "import speech_recognition as sr; print(sr.Microphone().list_microphone_indexes())"`

### **Issue: GUI window doesn't open**
**Fix:** Make sure X11/display server is running on macOS:
```bash
# Or use voice-only mode instead
python main.py
```

## 📊 System Architecture

```
main.py (MIND orchestrator)
├── ears.py (listen) → Speech Recognition
├── brain.py (think) → OpenAI LLM or demo responses
├── voice.py (speak) → Text-to-Speech
├── skills.py (act) → System commands & web browsing
└── gui_v2.py (UI) → Modern customtkinter interface
```

## 🎯 Next Steps

1. **Test with voice:** Try the GUI and say "What time is it?"
2. **Add API key:** Get yours from OpenAI for full AI responses
3. **Explore skills:** Try different commands to see what MIND can do
4. **Customize:** Edit `.env` to adjust temperature, model, max tokens

## 📚 Resources

- [OpenAI API Keys](https://platform.openai.com/api-keys)
- [Speech Recognition Library](https://github.com/Uberi/speech_recognition)
- [pyttsx3 Documentation](https://pyttsx3.readthedocs.io/)
- [customtkinter GitHub](https://github.com/TomSchimansky/CustomTkinter)

---

**MIND is ready to go! 🎉 Start with GUI mode and enjoy!**
