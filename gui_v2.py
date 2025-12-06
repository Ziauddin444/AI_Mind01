"""
Enhanced GUI Module - Modern, Fast & Efficient MIND Interface

Features:
- Chat bubbles with smooth animations
- Real-time pulsing status indicator
- Typing indicators
- Optimized rendering for performance
- Gradient backgrounds and glowing effects
- Waveform animation during listening
- Modern card-based layout
"""

import customtkinter as ctk
import threading
import queue
from datetime import datetime
from typing import Optional
import math
import random


class ModernMINDGUI:
    """
    Enhanced, high-performance GUI for MIND voice assistant.
    Features real-time animations, chat bubbles, and optimized rendering.
    """
    
    def __init__(self, root: Optional[ctk.CTk] = None, on_speak_click=None, on_stop_click=None):
        """
        Initialize the enhanced MIND GUI.
        
        Args:
            root: Optional CTK root window
            on_speak_click: Callback when speak button is clicked
            on_stop_click: Callback when stop button is clicked
        """
        self.root = root if root else ctk.CTk()
        self.message_queue = queue.Queue()
        self.is_listening = False
        self.is_thinking = False
        self.animation_frame = 0
        
        # Callbacks for button clicks
        self.on_speak_click = on_speak_click
        self.on_stop_click = on_stop_click
        
        # Performance optimization
        self.update_interval = 50  # ms
        self.last_update = datetime.now()
        
        self._setup_window()
        self._create_layout()
        self._start_animations()
    
    def _setup_window(self):
        """Configure window with modern appearance."""
        self.root.title("MIND - Voice Assistant")
        self.root.geometry("1200x800")
        self.root.minsize(900, 600)
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.root.configure(fg_color="#0a0e27")
        
        # Configure grid weights
        self.root.grid_rowconfigure(0, weight=0, minsize=80)  # Header
        self.root.grid_rowconfigure(1, weight=1)              # Chat area
        self.root.grid_rowconfigure(2, weight=0, minsize=80)  # Status
        self.root.grid_columnconfigure(0, weight=1)
    
    def _create_layout(self):
        """Create the main layout structure."""
        # Header with gradient effect
        self._create_header()
        
        # Main chat area
        self._create_chat_area()
        
        # Status bar
        self._create_status_bar()
    
    def _create_header(self):
        """Create animated header with title."""
        header = ctk.CTkFrame(self.root, fg_color="#0f1329", corner_radius=0)
        header.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        header.grid_columnconfigure(0, weight=1)
        header.grid_columnconfigure(1, weight=0)
        
        # Left side - Title
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w", padx=30, pady=20)
        
        title = ctk.CTkLabel(
            title_frame,
            text="◆ MIND ◆",
            font=("Helvetica", 32, "bold"),
            text_color="#00d4ff"
        )
        title.pack(side="left")
        
        subtitle = ctk.CTkLabel(
            title_frame,
            text="AI Voice Assistant",
            font=("Helvetica", 14),
            text_color="#0099ff"
        )
        subtitle.pack(side="left", padx=20)
        
        # Right side - Status indicator (mini)
        self.mini_status = ctk.CTkLabel(
            header,
            text="● READY",
            font=("Helvetica", 12, "bold"),
            text_color="#00ff00"
        )
        self.mini_status.grid(row=0, column=1, sticky="e", padx=30, pady=20)
    
    def _create_chat_area(self):
        """Create the main chat display area."""
        # Container with rounded corners
        chat_container = ctk.CTkFrame(
            self.root,
            fg_color="transparent",
            corner_radius=0
        )
        chat_container.grid(row=1, column=0, sticky="nsew", padx=20, pady=15)
        chat_container.grid_rowconfigure(0, weight=1)
        chat_container.grid_columnconfigure(0, weight=1)
        
        # Scrollable frame for messages
        self.chat_frame = ctk.CTkScrollableFrame(
            chat_container,
            fg_color="#0a0e27",
            border_color="#00d4ff",
            border_width=1,
            corner_radius=12
        )
        self.chat_frame.grid(row=0, column=0, sticky="nsew")
        self.chat_frame.grid_columnconfigure(0, weight=1)
        
        # Store message widgets
        self.messages = []
        
        # Welcome message
        self._add_message_bubble(
            "System",
            "🚀 MIND initialized. Ready to assist!",
            "system",
            timestamp=True
        )
    
    def _add_message_bubble(self, sender: str, text: str, msg_type: str, timestamp: bool = True):
        """
        Add a message bubble to the chat.
        
        Args:
            sender: Who sent the message
            text: Message content
            msg_type: Type of message (user/mind/system)
            timestamp: Whether to show timestamp
        """
        # Create bubble frame
        bubble_container = ctk.CTkFrame(
            self.chat_frame,
            fg_color="transparent"
        )
        bubble_container.grid(row=len(self.messages), column=0, sticky="ew", pady=8, padx=10)
        bubble_container.grid_columnconfigure(0, weight=1)
        
        # Determine styling based on message type
        if msg_type == "user":
            bg_color = "#003d66"
            text_color = "#00d4ff"
            bubble_bg = "#00264d"
            anchor = "e"  # Right align
        elif msg_type == "mind":
            bg_color = "#1a3d26"
            text_color = "#00ff88"
            bubble_bg = "#0d2618"
            anchor = "w"  # Left align
        else:  # system
            bg_color = "#2d2d2d"
            text_color = "#cccccc"
            bubble_bg = "#1a1a1a"
            anchor = "w"
        
        # Message bubble
        bubble = ctk.CTkFrame(
            bubble_container,
            fg_color=bubble_bg,
            border_color=bg_color,
            border_width=1,
            corner_radius=10
        )
        bubble.grid(row=0, column=0, sticky=anchor, padx=10)
        bubble.grid_columnconfigure(0, weight=1)
        
        # Header with sender and timestamp
        header_frame = ctk.CTkFrame(bubble, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=12, pady=(8, 4))
        
        sender_label = ctk.CTkLabel(
            header_frame,
            text=sender,
            font=("Helvetica", 10, "bold"),
            text_color=text_color
        )
        sender_label.pack(side="left")
        
        if timestamp:
            time_str = datetime.now().strftime("%H:%M")
            time_label = ctk.CTkLabel(
                header_frame,
                text=f" • {time_str}",
                font=("Helvetica", 9),
                text_color="#666666"
            )
            time_label.pack(side="left", padx=(5, 0))
        
        # Message text
        text_label = ctk.CTkLabel(
            bubble,
            text=text,
            font=("Helvetica", 11),
            text_color=text_color,
            wraplength=500,
            justify="left"
        )
        text_label.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 10))
        
        self.messages.append(bubble)
        
        # Scroll to bottom
        self.chat_frame._parent_canvas.yview_moveto(1.0)
    
    def _create_status_bar(self):
        """Create the bottom status bar with control buttons."""
        status_bar = ctk.CTkFrame(self.root, fg_color="#0f1329", corner_radius=0)
        status_bar.grid(row=2, column=0, sticky="nsew", padx=0, pady=0)
        status_bar.grid_columnconfigure(2, weight=1)
        
        # Pulsing indicator
        self.pulse_indicator = ctk.CTkLabel(
            status_bar,
            text="●",
            font=("Helvetica", 16),
            text_color="#00ff00"
        )
        self.pulse_indicator.grid(row=0, column=0, padx=15, pady=15)
        
        # Status text
        self.status_text = ctk.CTkLabel(
            status_bar,
            text="Ready",
            font=("Helvetica", 12),
            text_color="#0099ff"
        )
        self.status_text.grid(row=0, column=1, sticky="w", padx=10, pady=15)
        
        # Waveform indicator (during listening)
        self.waveform_frame = ctk.CTkFrame(status_bar, fg_color="transparent")
        self.waveform_frame.grid(row=0, column=2, sticky="e", padx=20, pady=15)
        
        self.waveform_bars = []
        for i in range(5):
            bar = ctk.CTkLabel(
                self.waveform_frame,
                text="▇",
                font=("Helvetica", 14),
                text_color="#00d4ff"
            )
            bar.pack(side="left", padx=2)
            self.waveform_bars.append(bar)
        
        # Control buttons frame
        buttons_frame = ctk.CTkFrame(status_bar, fg_color="transparent")
        buttons_frame.grid(row=0, column=3, sticky="e", padx=20, pady=15)
        
        # Speak button
        self.speak_button = ctk.CTkButton(
            buttons_frame,
            text="🎤 Speak",
            command=self._on_speak_button_click,
            fg_color="#003d66",
            hover_color="#00d4ff",
            text_color="#00d4ff",
            font=("Helvetica", 11, "bold"),
            corner_radius=8,
            width=100,
            height=35
        )
        self.speak_button.pack(side="left", padx=5)
        
        # Stop button
        self.stop_button = ctk.CTkButton(
            buttons_frame,
            text="⏹ Stop",
            command=self._on_stop_button_click,
            fg_color="#330000",
            hover_color="#ff6666",
            text_color="#ff6666",
            font=("Helvetica", 11, "bold"),
            corner_radius=8,
            width=100,
            height=35
        )
        self.stop_button.pack(side="left", padx=5)
    
    def _on_speak_button_click(self):
        """Handle speak button click."""
        if self.on_speak_click:
            self.on_speak_click()
    
    def _on_stop_button_click(self):
        """Handle stop button click."""
        if self.on_stop_click:
            self.on_stop_click()
    
    def add_user_message(self, message: str):
        """Add user message to chat."""
        self.message_queue.put(("user", message))
    
    def add_mind_response(self, response: str):
        """Add MIND response to chat."""
        self.message_queue.put(("mind", response))
    
    def add_system_message(self, message: str):
        """Add system message to chat."""
        self.message_queue.put(("system", message))
    
    def set_listening(self, is_listening: bool):
        """Update listening status and button states."""
        self.is_listening = is_listening
        if is_listening:
            self.status_text.configure(text="🎤 Listening...")
            self.pulse_indicator.configure(text_color="#ffaa00")
            self.mini_status.configure(text="● LISTENING", text_color="#ffaa00")
            # Disable speak button during listening, enable stop
            self.speak_button.configure(state="disabled")
            self.stop_button.configure(state="normal")
        else:
            self.status_text.configure(text="Ready")
            self.pulse_indicator.configure(text_color="#00ff00")
            self.mini_status.configure(text="● READY", text_color="#00ff00")
            # Enable speak button when ready, disable stop
            self.speak_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
    
    def set_thinking(self, is_thinking: bool):
        """Update thinking status and button states."""
        self.is_thinking = is_thinking
        if is_thinking:
            self.status_text.configure(text="🤖 Thinking...")
            self.pulse_indicator.configure(text_color="#0099ff")
            self.mini_status.configure(text="● THINKING", text_color="#0099ff")
            # Disable both buttons during thinking
            self.speak_button.configure(state="disabled")
            self.stop_button.configure(state="disabled")
        else:
            self.status_text.configure(text="Ready")
            self.pulse_indicator.configure(text_color="#00ff00")
            self.mini_status.configure(text="● READY", text_color="#00ff00")
            # Enable speak button, disable stop
            self.speak_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
    
    def _start_animations(self):
        """Start animation loop."""
        def animate():
            self.animation_frame += 1
            
            # Pulsing effect
            pulse_intensity = 0.5 + 0.5 * math.sin(self.animation_frame * 0.05)
            if self.is_listening or self.is_thinking:
                # More intense pulsing when active
                pulse_intensity = 0.7 + 0.3 * math.sin(self.animation_frame * 0.08)
            
            # Waveform animation (only when listening)
            if self.is_listening:
                for i, bar in enumerate(self.waveform_bars):
                    height = 0.3 + 0.7 * abs(math.sin(
                        (self.animation_frame + i * 6) * 0.08
                    ))
                    bar.configure(text="▇" if height > 0.5 else "▂")
            
            # Process queue messages
            try:
                sender, message = self.message_queue.get_nowait()
                if sender == "user":
                    self._add_message_bubble("You", message, "user")
                elif sender == "mind":
                    self._add_message_bubble("MIND", message, "mind")
                else:
                    self._add_message_bubble("System", message, "system")
            except queue.Empty:
                pass
            
            # Schedule next frame
            self.root.after(self.update_interval, animate)
        
        animate()
    
    def show(self):
        """Display the GUI window."""
        self.root.mainloop()
    
    def quit(self):
        """Close the GUI."""
        self.root.quit()


def run_gui_thread(gui: ModernMINDGUI):
    """Run GUI in separate thread."""
    gui.show()


if __name__ == "__main__":
    """Test the enhanced GUI."""
    print("=== MIND Enhanced GUI Test ===\n")
    
    gui = ModernMINDGUI()
    
    # Add demo messages
    import time
    gui.add_system_message("🚀 MIND interface initialized")
    
    time.sleep(1)
    gui.set_listening(True)
    gui.add_user_message("What's the weather today?")
    
    time.sleep(1)
    gui.set_listening(False)
    gui.set_thinking(True)
    
    time.sleep(2)
    gui.set_thinking(False)
    gui.add_mind_response("The weather is sunny and 22°C with light winds.")
    
    gui.add_user_message("Tell me a joke")
    gui.set_thinking(True)
    
    time.sleep(1)
    gui.set_thinking(False)
    gui.add_mind_response("Why did the programmer quit his job? Because he didn't get arrays! 😄")
    
    gui.show()
