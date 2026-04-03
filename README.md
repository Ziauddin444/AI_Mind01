# 🧠 MIND — AI Voice Assistant

<div align="center">

**Modular Intelligent Natural Dialogue**

A Python-based AI voice assistant with a modern GUI — talk or type, and MIND responds with intelligence.

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎤 **Voice Input** | Speak naturally — MIND listens via microphone |
| ⌨️ **Text Input** | Type questions directly in the GUI |
| 🤖 **AI Responses** | Powered by OpenAI GPT (works in demo mode without API key) |
| 🔊 **Voice Output** | MIND speaks its responses back to you |
| 🎨 **Modern GUI** | Premium dark interface with animated status indicators |
| ⚡ **Skills System** | Built-in actions: time, date, screenshots, web search, system info |
| 💬 **Chat Bubbles** | Color-coded message display with timestamps |

## 🏗️ Architecture

```
MIND/
├── main_with_gui.py    # 🚀 Main entry point (GUI + voice)
├── main.py             # Voice-only mode
├── gui_v2.py           # Premium GUI interface
├── brain.py            # 🧠 LLM integration (OpenAI GPT)
├── ears.py             # 👂 Speech recognition (microphone → text)
├── voice.py            # 🔊 Text-to-speech output
├── skills.py           # ⚡ Built-in commands & actions
├── wake_word.py        # 🗣️ "Hey MIND" wake word detection
├── config.py           # ⚙️ Configuration management
├── requirements.txt    # 📦 Python dependencies
└── .env.example        # 🔑 API key template
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+**
- **macOS / Linux / Windows**
- **Microphone** (optional — you can type instead)
- **OpenAI API key** (optional — demo mode works without it)

#### macOS specific
```bash
brew install portaudio   # Required for microphone input
```

#### Ubuntu/Debian
```bash
sudo apt-get install python3-pyaudio portaudio19-dev
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/AI_Mind01.git
cd AI_Mind01

# 2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
pip install customtkinter

# 4. Configure API keys (optional)
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### Run MIND

```bash
# With GUI (recommended)
python main_with_gui.py

# Voice-only mode
python main.py

# GUI demo (no voice/API needed)
python gui_v2.py
```

## 💡 Usage

### GUI Mode
1. **Type a message** in the input field at the bottom and press **Enter**
2. Or click **🎤 Speak** to use voice input
3. MIND will process your question and respond (both text and voice)
4. Click **⏹ Stop** to cancel voice listening

### What You Can Ask

| Category | Example Commands |
|----------|-----------------|
| 💬 Chat | "Hello", "Tell me a joke", "How are you?" |
| 🕐 Time/Date | "What time is it?", "What's the date?" |
| 📸 Screenshot | "Take a screenshot" |
| 🌐 Web | "Open Google", "Search YouTube" |
| 💻 System | "System info", "Check CPU" |
| ❓ General | Any question — powered by OpenAI GPT |

### Demo Mode

Don't have an OpenAI API key? No problem! MIND includes a **demo mode** that provides intelligent local responses for common questions. You can try the GUI, voice, and text features without any API key.

## ⚙️ Configuration

Edit your `.env` file to customize MIND:

```env
# Required for full AI responses (demo mode works without this)
OPENAI_API_KEY=sk-your-key-here

# Optional tweaks
OPENAI_MODEL=gpt-3.5-turbo        # or gpt-4
OPENAI_TEMPERATURE=0.7             # 0.0 = precise, 1.0 = creative
OPENAI_MAX_TOKENS=500              # Response length limit
```

## 🛠️ Extending MIND

### Add New Skills

Edit `skills.py` to add custom commands:

```python
def my_custom_skill():
    """Your custom skill."""
    return "Custom skill executed!"
```

Then register it in `main.py` under the `act()` method.

### Change the Voice

Edit `voice.py` to adjust speech properties:

```python
engine.setProperty('rate', 150)    # Speed (words per minute)
engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
```

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `SpeechRecognition` | Microphone → text conversion |
| `pyttsx3` | Text → speech output |
| `openai` | GPT API integration |
| `customtkinter` | Modern GUI framework |
| `python-dotenv` | Environment variable management |
| `psutil` | System information |
| `pyautogui` | Screenshots & automation |

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/your-feature`
3. **Commit** your changes: `git commit -m "Add your feature"`
4. **Push** to the branch: `git push origin feature/your-feature`
5. **Open** a Pull Request

### Ideas for Contribution

- 🌍 Multi-language support
- 🧠 Conversation memory / context
- 📱 Mobile-friendly web interface
- 🔌 Plugin system for skills
- 🎵 Music control integration
- 📧 Email reading/sending
- 🏠 Smart home integration

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ using Python**

⭐ Star this repo if you find it useful!

</div>
