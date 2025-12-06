# ⚡ MIND Quick Reference Card

## 🚀 START HERE

```bash
cd "/Users/ziauddin/minid 2"
python main_with_gui.py
```

**That's it!** A window will open with MIND running.

---

## 🎤 How to Use

1. **Click "Speak"** button → Microphone activates (you'll hear "Listening...")
2. **Say your command** → e.g., "What time is it?"
3. **MIND responds** → Both text and voice output
4. **Click "Stop"** to stop (optional, automatic timeout)

---

## 💬 Example Commands

| Command | Response |
|---------|----------|
| "What time is it?" | Current time |
| "What's the date?" | Today's date |
| "Tell me a joke" | Random joke |
| "Hello" | Friendly greeting |
| "Exit" / "Quit" | Closes MIND |

---

## ⚙️ Configuration

**Edit:** `/Users/ziauddin/minid 2/.env`

```ini
# Get key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-your-key-here

OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=500
```

**Note:** Works great even WITHOUT a key (demo mode)

---

## 🔄 Alternative Ways to Run

| Method | Command |
|--------|---------|
| GUI Mode | `python main_with_gui.py` |
| Voice Only | `python main.py` |
| Quick Test | `python -c "from main import MIND; m=MIND(); print(m.think('hi'))"` |

---

## 🆘 Common Issues

| Problem | Solution |
|---------|----------|
| Window won't open | Try: `python main.py` (voice mode) |
| No sound | Check system volume, speaker settings |
| Microphone not working | macOS: System Settings → Sound → Microphone |
| Commands not recognized | Speak clearly, try simple commands first |
| API errors | Normal - MIND uses demo mode automatically |

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `main.py` | MIND orchestrator core |
| `main_with_gui.py` | GUI launcher (with threading) |
| `brain.py` | LLM integration (OpenAI) |
| `ears.py` | Speech recognition |
| `voice.py` | Text-to-speech output |
| `skills.py` | System commands & actions |
| `gui_v2.py` | Modern GUI interface |
| `.env` | Configuration (API keys) |

---

## 🎯 System Requirements

✅ **Installed & Ready:**
- Python 3.13
- All required packages
- Virtual environment
- GUI library (customtkinter)
- Audio library (pyaudio)

---

## 📊 What Works

✅ Voice recognition (English)
✅ Text-to-speech (automatic)
✅ Time & date queries
✅ System information
✅ Web browsing commands
✅ Screenshot capture
✅ Volume control
✅ Beautiful modern GUI
✅ Demo mode (no API key needed)

---

## 🌟 Pro Tips

1. **Try Demo Mode First** - Works without API key, great for testing
2. **Add API Key Later** - Upgrade to full AI when ready
3. **Use Voice Mode** - Most natural way to interact
4. **Check System Sound** - Ensure speakers/headphones are connected
5. **Keep It Simple** - Start with basic time/date queries

---

## 📞 Need Help?

See full documentation:
- `TROUBLESHOOTING.md` - Detailed troubleshooting guide
- `DEMO_MODE_GUIDE.md` - How demo mode works
- `RESOLUTION_SUMMARY.md` - What was fixed
- `README.md` - Project overview

---

**Ready?** Just run: `python main_with_gui.py` 🎉
