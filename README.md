# MIND Voice Assistant

A modular Python-based voice assistant inspired by JARVIS, featuring four core capabilities:

## Architecture

```
MIND/
├── mind/                    # Main package
│   ├── __init__.py
│   ├── listen/             # Audio input & speech recognition
│   │   └── __init__.py
│   ├── think/              # LLM integration (OpenAI)
│   │   └── __init__.py
│   ├── speak/              # Text-to-speech output
│   │   └── __init__.py
│   ├── act/                # Command execution & actions
│   │   └── __init__.py
│   └── utils/              # Configuration & utilities
│       ├── __init__.py
│       ├── config.py
│       └── logger.py
├── tests/                  # Unit tests (to be implemented)
├── main.py                 # Main entry point and orchestrator
├── requirements.txt        # Python dependencies
├── .env.example           # Configuration template
└── README.md              # This file
```

## Core Capabilities

### 1. **Listen** (`mind/listen/`)
Captures audio from the microphone and converts it to text using the SpeechRecognition library.

### 2. **Think** (`mind/think/`)
Sends the recognized text to OpenAI's LLM to generate intelligent, context-aware responses.

### 3. **Speak** (`mind/speak/`)
Converts the LLM's text response to natural-sounding speech using pyttsx3 and plays it through speakers.

### 4. **Act** (`mind/act/`)
Executes system commands and actions based on intent detection:
- Opens applications
- Checks system information (time, date, battery, CPU, memory, disk)
- Controls system volume
- Takes screenshots
- Browses the web
- Gets weather and news from APIs

### 5. **GUI** (`gui.py`)
Modern futuristic interface with real-time chat display:
- Circular "MIND ONLINE" status indicator
- Color-coded messages (user, MIND, system)
- Timestamps for each message
- Status updates (Listening, Thinking, Ready)
- Cyan/Blue theme on dark background

## Main Loop Flow

```
1. Listen → Capture audio input
2. Think  → Process with LLM
3. Speak  → Output response
4. Act    → Execute any necessary commands
```

With GUI, real-time display of:
- User input
- MIND responses
- System status
- Listening/thinking indicators

## Setup & Installation

1. **Clone or download the project** and navigate to the directory.

2. **Create a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install customtkinter  # For GUI
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key and other API keys
   ```

5. **Run MIND**:

   **With GUI (Recommended)**:
   ```bash
   python main_with_gui.py
   ```
   
   **Voice-only mode**:
   ```bash
   python main.py
   ```

## Dependencies

- **SpeechRecognition**: Audio capture and speech-to-text conversion
- **pyaudio**: Microphone input handling
- **pyttsx3**: Offline text-to-speech
- **openai**: LLM integration with OpenAI API
- **python-dotenv**: Environment variable management
- **requests**: HTTP client for API calls
- **psutil**: System utilities for command execution
- **pydantic**: Configuration validation
- **pyautogui**: Screenshot and system automation
- **customtkinter**: Modern GUI framework

## Project Status

This is a **skeleton/structure project**. All module files include:
- Clear responsibility definitions
- Method signatures and docstrings
- TODO markers for implementation

## Next Steps

1. Implement `listen/AudioListener` class
2. Implement `think/LLMProcessor` class
3. Implement `speak/AudioSpeaker` class
4. Implement `act/CommandExecutor` class
5. Implement utility classes (Config, Logger)
6. Add error handling and logging throughout
7. Write unit tests in `tests/`
8. Add advanced features (context memory, custom commands, etc.)

## License

MIT
