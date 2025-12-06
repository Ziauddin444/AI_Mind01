# How to Integrate MIND GUI with Main Loop

This guide explains how to connect the futuristic GUI to your existing MIND voice assistant.

## GUI Features

✨ **Modern Design**:
- Black background (#0a0e27) with cyan/blue theme
- Futuristic "Orbitron" font
- Circular "MIND ONLINE" status indicator
- Real-time chat display
- Status indicators (Listening, Thinking, Ready)

🔧 **Features**:
- Thread-safe message queue for displaying text
- Color-coded messages (user, MIND, system)
- Timestamps for each message
- Clear chat button
- Exit button
- Status updates with color changes

---

## Integration Methods

### Method 1: GUI in Separate Thread (RECOMMENDED)

This runs the GUI in a separate thread while the main MIND loop runs independently.

**File: `main_with_gui.py`**

```python
import threading
import time
from gui import MINDGUI
from main import MIND

def run_mind_with_gui():
    """Run MIND assistant with GUI in separate threads."""
    
    # Create GUI
    gui = MINDGUI()
    
    # Create MIND assistant
    mind = MIND()
    
    # Start GUI in separate thread
    gui_thread = threading.Thread(target=gui.show, daemon=True)
    gui_thread.start()
    
    # Run MIND main loop
    gui.add_system_message("MIND initializing...")
    mind.main_loop()

if __name__ == "__main__":
    run_mind_with_gui()
```

### Method 2: GUI in Main Thread with Polling

This runs the GUI in the main thread and polls for updates.

**File: `main_with_gui_polling.py`**

```python
import threading
from gui import MINDGUI
from main import MIND

def run_mind_loop(mind, gui):
    """Run MIND loop in a separate thread."""
    gui.add_system_message("MIND listening...")
    while gui.root.winfo_exists():  # Check if GUI window is still open
        try:
            # Step 1: LISTEN
            gui.set_listening(True)
            print("\n[Listening...]")
            user_input = mind.listen()
            gui.set_listening(False)
            
            if not user_input:
                print("[No input detected]")
                continue
            
            # Check for exit commands
            if user_input.lower() in ["stop", "exit", "quit", "bye", "goodbye"]:
                gui.add_system_message("Shutting down...")
                mind.speak("Goodbye!")
                break
            
            gui.add_user_message(user_input)
            print(f"[You said]: {user_input}")
            
            # Step 2-4: ACT (check for skills first)
            print("[Checking skills...]")
            action_result = mind.act(user_input)
            
            if action_result:
                # A skill was executed
                print(f"[Action]: {action_result}")
                gui.add_mind_response(action_result)
                mind.speak(action_result)
            else:
                # No skill matched, use LLM for chat
                print("[Thinking...]")
                gui.set_thinking(True)
                response = mind.think(user_input)
                gui.set_thinking(False)
                
                if not response:
                    error_msg = "Sorry, I had trouble processing that."
                    gui.add_mind_response(error_msg)
                    mind.speak(error_msg)
                    continue
                
                print(f"[MIND responds]: {response}")
                gui.add_mind_response(response)
                
                # Step 3: SPEAK
                print("[Speaking...]")
                mind.speak(response)
        
        except KeyboardInterrupt:
            print("\n[Interrupted by user]")
            gui.add_system_message("Interrupted by user")
            break
        except Exception as e:
            print(f"Error: {e}")
            error_msg = f"Error: {e}"
            gui.add_system_message(error_msg)
            continue

def main():
    """Main entry point with GUI."""
    # Create GUI
    gui = MINDGUI()
    
    # Create MIND
    mind = MIND()
    
    # Start MIND loop in separate thread
    mind_thread = threading.Thread(target=run_mind_loop, args=(mind, gui), daemon=False)
    mind_thread.start()
    
    # Run GUI in main thread
    try:
        gui.show()
    except KeyboardInterrupt:
        print("\nGUI closed")
    finally:
        mind.shutdown()

if __name__ == "__main__":
    main()
```

---

## Testing the GUI

### 1. Test GUI Standalone

```bash
cd /Users/ziauddin/Desktop/MIND
source venv/bin/activate
python3 gui.py
```

This shows a demo with sample messages.

### 2. Test GUI with MIND Loop

Create `main_with_gui.py` (see Method 1 above) and run:

```bash
cd /Users/ziauddin/Desktop/MIND
source venv/bin/activate
python3 main_with_gui.py
```

---

## GUI API Reference

### Creating GUI Instance

```python
from gui import MINDGUI

gui = MINDGUI()  # Create GUI
gui.show()       # Display window
```

### Adding Messages

```python
# Add user message
gui.add_user_message("Hello MIND")

# Add MIND response
gui.add_mind_response("Hi there! How can I help?")

# Add system message
gui.add_system_message("System initialized")
```

### Status Updates

```python
# Set listening status (orange indicator)
gui.set_listening(True)
gui.set_listening(False)

# Set thinking status (blue indicator)
gui.set_thinking(True)
gui.set_thinking(False)

# Custom status
gui.set_status("Custom Status", "#00ff00")
```

### Other Methods

```python
# Clear chat
gui.clear_chat()

# Update GUI (if running in polling mode)
gui.update()
```

---

## Color Theme

The GUI uses a cyberpunk color scheme:

- **Background**: `#0a0e27` (Dark blue-black)
- **Primary Accent**: `#00d4ff` (Cyan)
- **Secondary Accent**: `#0099ff` (Blue)
- **Text (MIND)**: `#00ff00` (Green)
- **Text (General)**: `#ffffff` (White)
- **Status (Ready)**: `#00ff00` (Green)
- **Status (Listening)**: `#ffaa00` (Orange)
- **Status (Thinking)**: `#0099ff` (Blue)

### Customize Colors

Edit the hex color codes in `gui.py`:

```python
# Header
title_label = ctk.CTkLabel(
    header_frame,
    text_color="#00d4ff"  # Change this
)

# Chat display
self.chat_display = ctk.CTkTextbox(
    chat_frame,
    text_color="#00ff00"  # Change this
)
```

---

## Troubleshooting

### GUI not appearing
- Make sure customtkinter is installed: `pip install customtkinter`
- Try running standalone first: `python3 gui.py`

### Text not updating
- Ensure you're using the thread-safe methods (queue-based)
- Don't call GUI methods directly from MIND thread - use `gui.add_*_message()` instead

### Crashes or freezes
- Check that both threads are daemon=True if not critical
- Use Method 1 (GUI in separate thread) for better stability

### Audio conflicts
- MIND speaks while GUI updates simultaneously
- This is normal - speech and GUI are independent

---

## Next Steps

1. Create `main_with_gui.py` using one of the methods above
2. Run it with: `python3 main_with_gui.py`
3. Speak commands and watch the GUI update in real-time
4. Customize colors and fonts in `gui.py` as desired

---

## Advanced: Custom GUI Modifications

### Change Font

```python
# In _create_header():
title_label = ctk.CTkLabel(
    header_frame,
    text="M I N D",
    font=("Arial", 32, "bold"),  # Change font here
    text_color="#00d4ff"
)
```

### Change Window Size

```python
# In _setup_window():
self.root.geometry("1200x800")  # Width x Height
```

### Add New Widgets

```python
# Add a progress bar for listening/thinking
progress_bar = ctk.CTkProgressBar(
    self.root,
    fg_color="#0099ff",
    progress_color="#00d4ff"
)
progress_bar.grid(row=4, column=0, sticky="ew", padx=20)
progress_bar.set(0.5)
```

---

## Requirements

- `customtkinter>=5.0` - Modern GUI framework
- All other MIND dependencies (speech_recognition, openai, etc.)

Install with:
```bash
pip install customtkinter
```
