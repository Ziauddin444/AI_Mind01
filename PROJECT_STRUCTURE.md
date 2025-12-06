# MIND Project Structure (Complete)

## Directory Layout

```
MIND/
│
├── main.py                      # Original MIND orchestrator (voice only)
├── main_with_gui.py            # NEW: MIND with GUI interface
├── gui.py                       # NEW: GUI implementation
│
├── mind/
│   ├── __init__.py
│   │
│   ├── listen/                 # Audio input & speech recognition
│   │   ├── __init__.py
│   │   └── ears.py            # listen() function
│   │
│   ├── think/                  # LLM integration
│   │   ├── __init__.py
│   │   └── brain.py           # think() function with OpenAI
│   │
│   ├── speak/                  # Text-to-speech output
│   │   ├── __init__.py
│   │   └── voice.py           # speak() function with pyttsx3
│   │
│   ├── act/                    # Command execution & skills
│   │   ├── __init__.py
│   │   ├── skills.py          # System commands & web browsing
│   │   └── internet_skills.py # NEW: Weather & news APIs
│   │
│   └── utils/                  # Utilities
│       ├── __init__.py
│       ├── config.py          # Configuration management
│       └── logger.py          # Logging setup
│
├── tests/                      # Unit tests directory
│
├── requirements.txt            # Python dependencies
├── .env.example               # Configuration template
├── .env                       # Your actual config (create from .env.example)
│
├── README.md                  # Main documentation
├── API_SETUP_GUIDE.md         # How to get API keys
├── GUI_INTEGRATION_GUIDE.md   # GUI integration details
├── GUI_QUICK_START.md         # GUI quick start guide
│
└── venv/                      # Virtual environment (created by you)
```

---

## File Descriptions

### Entry Points

| File | Purpose |
|------|---------|
| `main.py` | Run MIND voice-only (no GUI) |
| `main_with_gui.py` | Run MIND with GUI (RECOMMENDED) |
| `gui.py` | GUI implementation (for testing) |

### Core Modules

| Module | File | Function |
|--------|------|----------|
| **Listen** | `mind/listen/ears.py` | `listen()` - Get voice input |
| **Think** | `mind/think/brain.py` | `think()` - Process with LLM |
| **Speak** | `mind/speak/voice.py` | `speak()` - Output voice |
| **Act** | `mind/act/skills.py` | System commands & web |
| **Act** | `mind/act/internet_skills.py` | Weather & news (NEW) |

---

## Configuration Files

| File | Purpose |
|------|---------|
| `.env.example` | Template - copy to `.env` and fill in |
| `.env` | Your actual API keys (don't commit!) |

### Required in .env:
```
OPENAI_API_KEY=your_key_here
OPENWEATHER_API_KEY=your_key_here
NEWSAPI_API_KEY=your_key_here
```

---

## How to Use

### Option 1: With GUI (Recommended)
```bash
python3 main_with_gui.py
```
✨ Modern interface, real-time chat, status indicators

### Option 2: Voice Only
```bash
python3 main.py
```
💬 Command line interface, no GUI

### Option 3: Test GUI Standalone
```bash
python3 gui.py
```
🖼️ Demo GUI with sample messages

---

## Features by Module

### Listen (ears.py)
✓ Capture microphone audio
✓ Speech-to-text conversion
✓ Ambient noise handling
✓ Retry logic

### Think (brain.py)
✓ OpenAI API integration
✓ Support for gpt-3.5-turbo & gpt-4
✓ Context-aware conversations
✓ Customizable system prompts

### Speak (voice.py)
✓ Offline text-to-speech
✓ Natural voice selection
✓ Adjustable rate & volume
✓ Cross-platform support

### Skills (skills.py)
✓ Application launching
✓ Time & date info
✓ Web browsing
✓ Screenshot capture
✓ Volume control
✓ System information (CPU, RAM, battery, disk)

### Internet Skills (internet_skills.py) - NEW
✓ Weather information
✓ Latest news headlines
✓ News by category
✓ News search

### GUI (gui.py) - NEW
✓ Futuristic design
✓ Real-time chat display
✓ Status indicators
✓ Thread-safe updates
✓ Color-coded messages

---

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Speech Recognition | SpeechRecognition library |
| Audio Capture | PyAudio |
| Text-to-Speech | pyttsx3 |
| LLM | OpenAI API |
| GUI | customtkinter |
| HTTP Requests | requests library |
| System Control | pyautogui, subprocess |
| System Info | psutil |
| Configuration | python-dotenv |

---

## Quick Command Reference

### Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install customtkinter
cp .env.example .env
# Edit .env with your API keys
```

### Running
```bash
# With GUI (recommended)
python3 main_with_gui.py

# Voice only
python3 main.py

# Test GUI
python3 gui.py
```

### Testing Modules
```bash
# Test listening
python3 -c "from mind.listen.ears import listen; print(listen())"

# Test speaking
python3 -c "from mind.speak.voice import speak; speak('Hello')"

# Test brain
python3 -c "from mind.think.brain import think; print(think('Hello'))"

# Test skills
python3 -c "from mind.act.skills import tell_time; print(tell_time())"

# Test internet skills
python3 -c "from mind.act.internet_skills import get_weather; print(get_weather('London'))"
```

---

## Voice Commands

### Time & Date
- "What time is it?"
- "What's the date?"
- "When is it?"

### Weather & News
- "What's the weather in [city]?"
- "Tell me the latest news"
- "Show me technology news"
- "Search for [topic] news"

### Applications
- "Open calculator"
- "Open notepad"
- "Open terminal"

### Web Browsing
- "Search Google for [query]"
- "Search YouTube for [query]"
- "Open GitHub"

### System Control
- "Take a screenshot"
- "Mute"
- "Increase volume"
- "Battery status"
- "System information"

### General Chat
- "Tell me a joke"
- "What is AI?"
- Any other general question

### Exit
- "Quit"
- "Exit"
- "Stop"
- "Goodbye"

---

## Architecture Diagram

```
┌─────────────────────────────────────┐
│         USER / VOICE INPUT          │
└────────────────┬────────────────────┘
                 │
         ┌───────▼─────────┐
         │  Listen (Ears)  │
         │  - Speech to    │
         │    Text (STT)   │
         └───────┬─────────┘
                 │
         ┌───────▼──────────┐
         │ Main Orchestrator│
         │ (main_with_gui.py)
         └──┬────────────┬──┘
            │            │
      ┌─────▼─────┐  ┌──▼─────────────┐
      │ Skills    │  │ Brain (LLM)    │
      │ Check     │  │ - OpenAI API   │
      │ - Apps    │  │ - gpt-3.5-turbo│
      │ - Time    │  └──┬─────────────┘
      │ - Weather │     │
      │ - News    │     │
      └─────┬─────┘     │
            │           │
            └─────┬─────┘
                  │
            ┌─────▼──────────┐
            │ Speak (Voice)  │
            │ - Text to      │
            │   Speech (TTS) │
            └─────┬──────────┘
                  │
         ┌────────▼────────┐
         │ GUI Updates +   │
         │ Audio Output    │
         └─────────────────┘
```

---

## Next Steps

1. ✅ Set up `.env` with API keys
2. ✅ Run `python3 main_with_gui.py`
3. ✅ Speak commands and see real-time responses
4. ✅ Customize GUI colors and theme
5. ✅ Extend with more skills
6. ✅ Deploy on your system

---

## Support & Documentation

- **Main Guide**: README.md
- **API Keys**: API_SETUP_GUIDE.md
- **GUI Details**: GUI_INTEGRATION_GUIDE.md
- **Quick Start**: GUI_QUICK_START.md
- **Code**: Well-commented source files

---

## License

MIT - Feel free to use and modify!
