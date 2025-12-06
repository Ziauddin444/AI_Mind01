"""
GUI Module - Graphical User Interface for MIND

A modern, futuristic GUI using customtkinter with:
- Black background with cyan/blue theme
- Circular "MIND ONLINE" status indicator
- Real-time chat display showing user input and AI responses
- Thread-safe integration with the main MIND loop
"""

import customtkinter as ctk
import threading
from typing import Optional, Callable
from datetime import datetime
import queue


class MINDGUI:
    """
    Modern GUI for MIND voice assistant using customtkinter.
    Provides real-time display of conversations and system status.
    """
    
    def __init__(self, root: Optional[ctk.CTk] = None):
        """
        Initialize the MIND GUI.
        
        Args:
            root: Optional CTK root window. Creates one if not provided.
        """
        self.root = root if root else ctk.CTk()
        self.message_queue = queue.Queue()
        self.is_listening = False
        self.is_thinking = False
        
        self._setup_window()
        self._create_widgets()
        self._start_queue_checker()
    
    def _setup_window(self):
        """Configure window properties and appearance."""
        # Window setup
        self.root.title("MIND - Modular Intelligent Natural Dialogue")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Set appearance mode
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        
        # Configure background
        self.root.configure(fg_color="#0a0e27")  # Dark blue-black background
        
        # Create main grid
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Top frame - Status and title
        self._create_header()
        
        # Middle frame - Status indicator (circular)
        self._create_status_indicator()
        
        # Bottom frame - Chat display
        self._create_chat_display()
        
        # Control buttons
        self._create_controls()
    
    def _create_header(self):
        """Create header with title and time."""
        header_frame = ctk.CTkFrame(
            self.root,
            fg_color="#0a0e27",
            corner_radius=0
        )
        header_frame.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text="M I N D",
            font=("Orbitron", 32, "bold"),
            text_color="#00d4ff"  # Cyan
        )
        title_label.pack(pady=15, padx=20)
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Modular Intelligent Natural Dialogue Assistant",
            font=("Orbitron", 12),
            text_color="#0099ff"  # Blue
        )
        subtitle_label.pack(pady=0, padx=20)
    
    def _create_status_indicator(self):
        """Create the circular status indicator showing 'MIND ONLINE'."""
        indicator_frame = ctk.CTkFrame(
            self.root,
            fg_color="#0a0e27",
            corner_radius=0
        )
        indicator_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        indicator_frame.grid_columnconfigure(0, weight=1)
        indicator_frame.grid_rowconfigure(0, weight=1)
        
        # Create a canvas for the circular indicator
        canvas_frame = ctk.CTkFrame(
            indicator_frame,
            fg_color="transparent",
            corner_radius=0
        )
        canvas_frame.grid(row=0, column=0, sticky="nsew")
        canvas_frame.grid_columnconfigure(0, weight=1)
        canvas_frame.grid_rowconfigure(0, weight=1)
        canvas_frame.grid_rowconfigure(1, weight=1)
        
        # Status circle (using frame as circular background)
        status_circle = ctk.CTkFrame(
            canvas_frame,
            width=200,
            height=200,
            corner_radius=100,
            fg_color="#001a33",  # Dark blue circle
            border_width=3,
            border_color="#00d4ff"  # Cyan border
        )
        status_circle.grid(row=0, column=0, pady=(40, 20))
        status_circle.grid_propagate(False)
        
        # Center label inside circle
        status_label = ctk.CTkLabel(
            status_circle,
            text="MIND\nONLINE",
            font=("Orbitron", 28, "bold"),
            text_color="#00d4ff",  # Cyan
            fg_color="transparent"
        )
        status_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # Status text below
        self.status_text = ctk.CTkLabel(
            canvas_frame,
            text="● Ready",
            font=("Orbitron", 12),
            text_color="#00ff00"  # Green
        )
        self.status_text.grid(row=1, column=0, pady=(0, 20))
        
        # Store reference for animation updates
        self.status_indicator = status_circle
        self.status_label = self.status_text
    
    def _create_chat_display(self):
        """Create the chat/conversation display area."""
        chat_frame = ctk.CTkFrame(
            self.root,
            fg_color="#0f1329",  # Slightly lighter dark blue
            corner_radius=15
        )
        chat_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        chat_frame.grid_columnconfigure(0, weight=1)
        chat_frame.grid_rowconfigure(0, weight=1)
        
        # Create scrollable text box
        self.chat_display = ctk.CTkTextbox(
            chat_frame,
            fg_color="#0a0e27",
            border_color="#00d4ff",
            border_width=2,
            text_color="#00ff00",  # Green text
            font=("Consolas", 11),
            corner_radius=10,
            wrap="word"
        )
        self.chat_display.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.chat_display.configure(state="disabled")  # Read-only
        
        # Add welcome message
        self._add_message("System", "MIND initialized. Ready to assist.", "system")
    
    def _create_controls(self):
        """Create control buttons."""
        control_frame = ctk.CTkFrame(
            self.root,
            fg_color="#0a0e27",
            corner_radius=0
        )
        control_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 20))
        control_frame.grid_columnconfigure(0, weight=1)
        control_frame.grid_columnconfigure(1, weight=1)
        control_frame.grid_columnconfigure(2, weight=1)
        
        # Clear button
        clear_btn = ctk.CTkButton(
            control_frame,
            text="Clear Chat",
            command=self.clear_chat,
            fg_color="#003366",
            hover_color="#0066cc",
            text_color="#00d4ff",
            font=("Orbitron", 11),
            corner_radius=8
        )
        clear_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        
        # Exit button
        exit_btn = ctk.CTkButton(
            control_frame,
            text="Exit MIND",
            command=self.root.quit,
            fg_color="#330000",
            hover_color="#cc0000",
            text_color="#ff6666",
            font=("Orbitron", 11),
            corner_radius=8
        )
        exit_btn.grid(row=0, column=2, padx=5, pady=5, sticky="ew")
    
    def _add_message(self, sender: str, message: str, msg_type: str = "normal"):
        """
        Add a message to the chat display.
        
        Args:
            sender: Who sent the message ("You", "MIND", "System")
            message: The message content
            msg_type: Message type ("user", "mind", "system")
        """
        # Enable text box for editing
        self.chat_display.configure(state="normal")
        
        # Format timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Create formatted message
        if msg_type == "system":
            formatted_msg = f"\n[{timestamp}] {sender}: {message}\n"
            # Add system color tag
            self.chat_display.insert("end", formatted_msg, "system")
        elif msg_type == "user":
            formatted_msg = f"\n[{timestamp}] You: {message}\n"
            self.chat_display.insert("end", formatted_msg, "user")
        else:  # MIND response
            formatted_msg = f"\n[{timestamp}] MIND: {message}\n"
            self.chat_display.insert("end", formatted_msg, "mind")
        
        # Scroll to bottom
        self.chat_display.see("end")
        
        # Disable again
        self.chat_display.configure(state="disabled")
    
    def add_user_message(self, message: str):
        """
        Add a user message to the display.
        Thread-safe via queue.
        
        Args:
            message: User's spoken command
        """
        self.message_queue.put(("user", message))
    
    def add_mind_response(self, response: str):
        """
        Add MIND's response to the display.
        Thread-safe via queue.
        
        Args:
            response: MIND's response text
        """
        self.message_queue.put(("mind", response))
    
    def add_system_message(self, message: str):
        """
        Add a system message to the display.
        Thread-safe via queue.
        
        Args:
            message: System message
        """
        self.message_queue.put(("system", message))
    
    def _start_queue_checker(self):
        """Start checking the message queue periodically."""
        def check_queue():
            try:
                sender, message = self.message_queue.get_nowait()
                if sender == "user":
                    self._add_message("You", message, "user")
                elif sender == "mind":
                    self._add_message("MIND", message, "mind")
                elif sender == "system":
                    self._add_message("System", message, "system")
            except queue.Empty:
                pass
            
            # Schedule next check
            self.root.after(100, check_queue)
        
        check_queue()
    
    def set_status(self, status: str, color: str = "#00ff00"):
        """
        Update the status indicator text.
        
        Args:
            status: Status text to display
            color: Color of the status text
        """
        self.status_label.configure(text=f"● {status}", text_color=color)
    
    def set_listening(self, is_listening: bool):
        """
        Update listening status visually.
        
        Args:
            is_listening: Whether currently listening
        """
        self.is_listening = is_listening
        if is_listening:
            self.set_status("Listening...", "#ffaa00")  # Orange
            self.status_indicator.configure(border_color="#ffaa00")
        else:
            self.set_status("Ready", "#00ff00")  # Green
            self.status_indicator.configure(border_color="#00d4ff")  # Cyan
    
    def set_thinking(self, is_thinking: bool):
        """
        Update thinking status visually.
        
        Args:
            is_thinking: Whether currently processing
        """
        self.is_thinking = is_thinking
        if is_thinking:
            self.set_status("Thinking...", "#0099ff")  # Blue
            self.status_indicator.configure(border_color="#0099ff")
        else:
            self.set_status("Ready", "#00ff00")  # Green
            self.status_indicator.configure(border_color="#00d4ff")  # Cyan
    
    def clear_chat(self):
        """Clear the chat display."""
        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")
        self._add_message("System", "Chat cleared.", "system")
    
    def show(self):
        """Display the GUI window."""
        self.root.mainloop()
    
    def update(self):
        """Update the GUI. Call this from main loop."""
        try:
            self.root.update()
        except:
            pass


def run_gui_thread(gui_instance: MINDGUI):
    """
    Run the GUI in a separate thread.
    
    Args:
        gui_instance: MINDGUI instance to run
    """
    gui_instance.show()


if __name__ == "__main__":
    """
    Test the GUI directly.
    """
    print("=== MIND GUI Test ===\n")
    
    # Create and show GUI
    gui = MINDGUI()
    
    # Add some demo messages
    gui.add_system_message("MIND interface initialized")
    gui.add_user_message("Hello MIND, what's the weather?")
    gui.add_mind_response("The current weather in your location is sunny and 22°C.")
    gui.add_user_message("Tell me a joke")
    gui.add_mind_response("Why did the AI go to school? To improve its neural networks!")
    gui.add_system_message("MIND is online and ready")
    
    # Test status updates
    import time
    gui.set_listening(True)
    
    gui.show()
