# MIND GUI - Quick Start Guide

## What You Get

A futuristic, real-time GUI for MIND featuring:

✨ **Visual Design**:
- Black background (#0a0e27) with cyan/blue accents
- Circular "MIND ONLINE" status indicator
- Futuristic "Orbitron" font
- 1000x700 window (resizable)

📊 **Features**:
- Real-time chat display with timestamps
- Color-coded messages:
  - **Green**: MIND responses
  - **Blue**: User messages
  - **Yellow**: System messages
- Status indicator with color changes:
  - 🟢 Green: Ready
  - 🟠 Orange: Listening
  - 🔵 Blue: Thinking
  - 🔴 Red: Offline

🎮 **Controls**:
- Clear Chat button
- Exit MIND button
- Automatic message scrolling

---

## Running the GUI Version

### Quick Start (Recommended)

```bash
cd /Users/ziauddin/Desktop/MIND
source venv/bin/activate
python3 main_with_gui.py
```

### Alternative: GUI Standalone (for testing)

```bash
python3 gui.py
```

This shows a demo with sample messages without needing microphone/API keys.

---

## What Happens

1. **GUI Window Opens** - Shows MIND ONLINE status
2. **MIND Initializes** - System message appears
3. **Ready to Listen** - Status shows "Ready" in green
4. **Speak a Command** - Say "What's the weather?" or "Tell me a joke"
5. **Response Appears** - Chat box shows:
   - Your spoken command
   - MIND's response
   - Audio plays automatically

---

## Example Interactions

### Weather Query
```
[12:34:56] You: What's the weather in London?
[12:34:57] MIND: In London: 15°C, partly cloudy. Feels like 13°C with 65% humidity.
```

### Time Check
```
[12:35:10] You: What time is it?
[12:35:10] MIND: 12:35 PM
```

### Application Launch
```
[12:35:20] You: Open calculator
[12:35:20] MIND: Opening calculator
```

### Chat Response
```
[12:35:30] You: Tell me a joke
[12:35:32] MIND: Why did the Python developer go to the gym? To get more bytes!
```

---

## Color Scheme

| Element | Color | Hex Code |
|---------|-------|----------|
| Background | Dark Blue-Black | #0a0e27 |
| Title Text | Cyan | #00d4ff |
| User Messages | Blue | #0099ff |
| MIND Responses | Green | #00ff00 |
| Border | Cyan | #00d4ff |
| Status (Ready) | Green | #00ff00 |
| Status (Listening) | Orange | #ffaa00 |
| Status (Thinking) | Blue | #0099ff |

---

## Customization

### Change the Title

Edit `gui.py`:
```python
title_label = ctk.CTkLabel(
    header_frame,
    text="M I N D",  # Change this
    font=("Orbitron", 32, "bold"),
    text_color="#00d4ff"
)
```

### Change Window Size

```python
self.root.geometry("1200x800")  # Width x Height
```

### Change Colors

```python
# In _setup_window():
self.root.configure(fg_color="#000000")  # Change background

# In _create_status_indicator():
status_circle = ctk.CTkFrame(
    canvas_frame,
    width=200,
    height=200,
    corner_radius=100,
    fg_color="#001a33",  # Change circle color
    border_color="#00d4ff"  # Change border
)
```

### Change Font

```python
font=("Arial", 28, "bold")  # Change from "Orbitron" to any other font
```

---

## Troubleshooting

### GUI won't open
- Check customtkinter is installed: `pip install customtkinter`
- Try standalone test: `python3 gui.py`

### Messages not appearing
- Make sure you're using `main_with_gui.py` not `main.py`
- Check microphone is working
- Verify API keys in `.env` file

### GUI freezes
- This is normal if listening takes long
- GUI updates while MIND is processing
- Never force-quit, use the "Exit MIND" button

### Slow response
- Check internet connection (for weather/news)
- API calls may take a few seconds
- GUI updates while processing

---

## Advanced Usage

### Run with Custom Theme

Edit `gui.py` line ~56:
```python
ctk.set_appearance_mode("light")  # Use light mode instead
```

### Add Custom Status Messages

```python
from gui import MINDGUI

gui = MINDGUI()
gui.set_status("Custom Status", "#ff00ff")  # Magenta
gui.add_system_message("Custom message here")
```

### Programmatic Control

```python
# From another script
gui = MINDGUI()

# Add messages
gui.add_user_message("Hello")
gui.add_mind_response("Hi there!")

# Update status
gui.set_listening(True)
gui.set_thinking(True)

# Show GUI
gui.show()
```

---

## Performance

- GUI updates: ~100ms polling rate
- Smooth animations and transitions
- Thread-safe message passing
- No lag when speaking/thinking

---

## Next Steps

1. Set up your `.env` file with API keys
2. Run: `python3 main_with_gui.py`
3. Enjoy MIND with a futuristic interface!
4. Customize colors and fonts to your liking
5. Share feedback and suggestions!

---

## Integration Details

See `GUI_INTEGRATION_GUIDE.md` for:
- Detailed integration methods
- API reference
- Thread safety information
- Advanced customization
