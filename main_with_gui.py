"""
MIND with GUI - Main entry point that combines MIND voice assistant with GUI

This file runs MIND in one thread and the GUI in the main thread.
Features:
- Wake word detection ("Hey MIND")
- GUI mainloop in main thread
- MIND voice loop in separate thread
- Manual speak/stop buttons as fallback
- Text input field for typing questions directly
"""

import threading
import sys
from gui_v2 import ModernMINDGUI
from main import MIND
from wake_word import WakeWordDetector


# Global variables for thread communication
speak_event = threading.Event()
stop_event = threading.Event()
wake_word_stop_event = threading.Event()
manual_input = None
mind_thread = None
gui_instance = None
wake_detector = None

# Queue for text input from GUI
import queue
text_input_queue = queue.Queue()


def run_mind_with_gui():
    """
    Run MIND assistant with GUI.
    
    - GUI mainloop runs in the main thread (required for Tkinter)
    - MIND voice loop runs in a separate thread
    - Manual speak/stop buttons control listening
    """
    global mind_thread, gui_instance
    
    # Create GUI with button callbacks
    print("Initializing MIND GUI...")
    gui_instance = ModernMINDGUI(
        on_speak_click=on_speak_button_click,
        on_stop_click=on_stop_button_click,
        on_text_submit=on_text_submit
    )
    
    # Create MIND assistant
    print("Initializing MIND assistant...")
    mind = MIND()
    
    # Start MIND main loop in separate thread (not GUI)
    print("Starting MIND thread...")
    mind_thread = threading.Thread(target=run_mind_main_loop, args=(mind, gui_instance), daemon=False)
    mind_thread.start()
    
    # Add startup message
    gui_instance.add_system_message("✨ MIND system initialized and online")
    gui_instance.add_system_message("🎤 Click 'Speak' button to start listening")
    gui_instance.set_listening(False)
    
    # Run GUI mainloop in main thread (REQUIRED for Tkinter)
    print("Starting GUI mainloop in main thread...")
    gui_instance.show()


def on_speak_button_click():
    """Callback when speak button is clicked (manual fallback)."""
    global speak_event, stop_event
    speak_event.set()
    stop_event.clear()
    print("[Speak button clicked - listening started]")


def on_stop_button_click():
    """Callback when stop button is clicked (manual fallback)."""
    global stop_event
    stop_event.set()
    print("[Stop button clicked - listening stopped]")


def on_text_submit(text: str):
    """Callback when text is submitted from GUI input field."""
    global text_input_queue
    print(f"[Text submitted]: {text}")
    text_input_queue.put(text)


def on_wake_word_detected():
    """Callback when wake word is detected."""
    global speak_event
    print("🎉 [Wake word 'Hey MIND' detected!]")
    speak_event.set()


def run_mind_main_loop(mind: MIND, gui: ModernMINDGUI):
    """
    Run the MIND main loop with GUI integration and wake word detection.
    
    Features:
    - Continuously listens for wake word ("Hey MIND") - optional
    - Automatically activates when wake word detected
    - Manual speak/stop buttons work as primary input method
    
    Args:
        mind: MIND assistant instance
        gui: ModernMINDGUI instance
    """
    global wake_detector, wake_word_stop_event
    
    mind.is_running = True
    mind.logger.info("MIND main loop started with GUI")
    
    # Create wake word detector (optional - will gracefully handle if microphone unavailable)
    ENABLE_WAKE_WORD = False  # Set to True to enable wake word detection
    wake_word_thread = None
    
    if ENABLE_WAKE_WORD:
        try:
            print("Initializing wake word detector...")
            wake_detector = WakeWordDetector(on_wake_word=on_wake_word_detected)
            
            # Start wake word detection in background thread
            wake_word_thread = threading.Thread(
                target=lambda: wake_detector.listen_continuously(wake_word_stop_event),
                daemon=True
            )
            wake_word_thread.start()
            
            gui.add_system_message("🎤 Wake word detection active - say 'Hey MIND'")
            gui.add_system_message("(or click Speak button to talk)")
        except Exception as e:
            print(f"⚠️ Could not initialize wake word detector: {e}")
            gui.add_system_message("⚠️ Wake word detection unavailable")
            gui.add_system_message("(Use Speak button to talk)")
    else:
        gui.add_system_message("🎤 Ready to listen - click 'Speak' button to talk")
    
    gui.set_listening(False)
    
    while mind.is_running:
        try:
            # ── Check for text input from GUI (non-blocking) ──
            text_from_gui = None
            try:
                text_from_gui = text_input_queue.get_nowait()
            except queue.Empty:
                pass
            
            if text_from_gui:
                # Process typed text through the same pipeline
                user_input = text_from_gui
                print(f"[Typed]: {user_input}")
                
                # Check for exit commands
                if user_input.lower() in ["stop", "exit", "quit", "bye", "goodbye", "sleep"]:
                    gui.add_system_message("Shutdown command received")
                    gui.add_mind_response("Goodbye! 👋")
                    mind.speak("Goodbye!")
                    break
                
                # Process: act first, then think
                gui.set_thinking(True)
                action_result = mind.act(user_input)
                
                if action_result:
                    gui.set_thinking(False)
                    gui.add_mind_response(action_result)
                    mind.speak(action_result)
                else:
                    response = mind.think(user_input)
                    gui.set_thinking(False)
                    if response:
                        gui.add_mind_response(response)
                        mind.speak(response)
                    else:
                        gui.add_mind_response("Sorry, I had trouble processing that.")
                        mind.speak("Sorry, I had trouble processing that.")
                
                gui.set_thinking(False)
                gui.set_listening(False)
                continue
            
            # ── Wait for speak button OR wake word (with timeout to check text queue) ──
            speak_event.wait(timeout=0.3)
            if not speak_event.is_set():
                continue  # Loop back to check text queue
            speak_event.clear()
            
            # Step 1: LISTEN
            gui.set_listening(True)
            gui.add_system_message("🎤 Listening — speak your command…")
            
            print("\n[Listening for command...]")
            user_input = mind.listen()
            
            # Check if stop button was clicked during listening
            if stop_event.is_set():
                stop_event.clear()
                gui.set_listening(False)
                gui.add_system_message("⏹ Listening stopped")
                print("[Listening stopped by user]")
                continue
            
            gui.set_listening(False)
            
            if not user_input:
                print("[No input detected]")
                gui.add_system_message("No speech detected — try typing your question below!")
                continue
            
            # Check for exit commands
            if user_input.lower() in ["stop", "exit", "quit", "bye", "goodbye", "sleep"]:
                gui.add_system_message("Shutdown command received")
                mind.logger.info("Shutting down MIND Assistant")
                gui.add_mind_response("Goodbye! 👋")
                mind.speak("Goodbye!")
                break
            
            # Display user message
            print(f"[You said]: {user_input}")
            gui.add_user_message(user_input)
            
            # Step 2-4: ACT (check for skills first)
            print("[Checking skills...]")
            gui.set_thinking(True)
            
            action_result = mind.act(user_input)
            
            if action_result:
                gui.set_thinking(False)
                print(f"[Action]: {action_result}")
                gui.add_mind_response(action_result)
                print("[Speaking...]")
                mind.speak(action_result)
            else:
                print("[Thinking...]")
                response = mind.think(user_input)
                gui.set_thinking(False)
                
                if not response:
                    error_msg = "Sorry, I had trouble processing that."
                    print(f"[Error]: {error_msg}")
                    gui.add_mind_response(error_msg)
                    mind.speak(error_msg)
                    continue
                
                print(f"[MIND responds]: {response}")
                gui.add_mind_response(response)
                print("[Speaking...]")
                mind.speak(response)
            
            # Reset status
            gui.set_thinking(False)
            gui.set_listening(False)
            print("[Ready - click Speak or type to continue]")
        
        except KeyboardInterrupt:
            print("\n[Interrupted by user]")
            gui.add_system_message("Interrupted — shutting down")
            mind.logger.info("MIND interrupted by user")
            break
        
        except Exception as e:
            print(f"[Error in loop]: {e}")
            mind.logger.error(f"Error in main loop: {e}")
            error_msg = f"Error: {str(e)[:100]}"
            gui.add_system_message(error_msg)
            gui.set_thinking(False)
            gui.set_listening(False)
            continue
    
    # Shutdown
    print("[Shutting down...]")
    gui.add_system_message("MIND shutting down...")
    mind.shutdown()
    gui.add_system_message("MIND offline")
    print("[MIND offline]")


def main():
    """Main entry point."""
    try:
        run_mind_with_gui()
    except KeyboardInterrupt:
        print("\n[Terminated by user]")
        sys.exit(0)
    except Exception as e:
        print(f"[Fatal error]: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
