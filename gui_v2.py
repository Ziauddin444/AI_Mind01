"""
Enhanced GUI Module - Premium MIND Voice Assistant Interface

Features:
- Glassmorphism-inspired design with frosted-glass panels
- Animated pulsing status orb (idle/listening/thinking)
- Chat bubbles with proper alignment (user right, MIND left)
- Text input field — type questions when speech recognition fails
- Smooth waveform animation during listening
- Premium color palette: deep navy, electric cyan, soft accents
- Keyboard shortcuts: Enter to send, Escape to clear
"""

import customtkinter as ctk
import threading
import queue
from datetime import datetime
from typing import Optional, Callable
import math
import time


# ─── Color Palette ───────────────────────────────────────────────────────────
COLORS = {
    # Backgrounds
    "bg_primary":       "#080c1a",     # Deep space navy
    "bg_secondary":     "#0d1229",     # Slightly lighter navy
    "bg_panel":         "#111633",     # Panel/card background
    "bg_header":        "#0a0f25",     # Header background
    "bg_input":         "#0e1330",     # Input field background

    # Accent colors
    "accent_cyan":      "#00d4ff",     # Primary accent - electric cyan
    "accent_blue":      "#0088ff",     # Secondary accent - bright blue
    "accent_purple":    "#7c3aed",     # Tertiary accent - vibrant purple
    "accent_green":     "#00e68a",     # Success / ready green
    "accent_orange":    "#ff9f43",     # Listening state orange
    "accent_red":       "#ff4757",     # Stop / error red

    # Text colors
    "text_primary":     "#e8eaf6",     # Primary text - soft white
    "text_secondary":   "#8892b0",     # Secondary text - muted blue-grey
    "text_dim":         "#4a5568",     # Dim text - for timestamps
    "text_cyan":        "#00d4ff",     # Cyan text for highlights

    # Chat bubble colors
    "bubble_user_bg":   "#0a2a4a",     # User message background
    "bubble_user_border": "#00588a",   # User message border
    "bubble_mind_bg":   "#0a2e1e",     # MIND message background
    "bubble_mind_border": "#00663a",   # MIND message border
    "bubble_system_bg": "#1a1a2e",     # System message background
    "bubble_system_border": "#2d2d5e", # System message border

    # Border / divider
    "border_subtle":    "#1a2040",     # Subtle border
    "border_glow":      "#00d4ff33",   # Glowing border (with alpha)
}


class ModernMINDGUI:
    """
    Premium GUI for MIND voice assistant.
    Features glassmorphism design, animated orb, chat bubbles, and text input.
    """

    def __init__(self, root: Optional[ctk.CTk] = None,
                 on_speak_click: Optional[Callable] = None,
                 on_stop_click: Optional[Callable] = None,
                 on_text_submit: Optional[Callable] = None):
        """
        Initialize the MIND GUI.

        Args:
            root: Optional CTK root window
            on_speak_click: Callback when speak button is clicked
            on_stop_click: Callback when stop button is clicked
            on_text_submit: Callback when text is submitted (receives text string)
        """
        self.root = root if root else ctk.CTk()
        self.message_queue = queue.Queue()
        self.is_listening = False
        self.is_thinking = False
        self.animation_frame = 0
        self.message_count = 0

        # Callbacks
        self.on_speak_click = on_speak_click
        self.on_stop_click = on_stop_click
        self.on_text_submit = on_text_submit

        # Animation state
        self._orb_pulse_phase = 0.0
        self._wave_phase = 0.0
        self._typing_dots = 0

        # Performance
        self.update_interval = 40  # ~25fps

        self._setup_window()
        self._create_layout()
        self._start_animation_loop()

    # ═══════════════════════════════════════════════════════════════════════
    #  WINDOW SETUP
    # ═══════════════════════════════════════════════════════════════════════

    def _setup_window(self):
        """Configure window with premium appearance."""
        self.root.title("MIND — AI Voice Assistant")
        self.root.geometry("1100x750")
        self.root.minsize(800, 550)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.root.configure(fg_color=COLORS["bg_primary"])

        # Grid: header | chat | input | status
        self.root.grid_rowconfigure(0, weight=0, minsize=90)   # Header
        self.root.grid_rowconfigure(1, weight=1)                # Chat
        self.root.grid_rowconfigure(2, weight=0, minsize=60)   # Text input
        self.root.grid_rowconfigure(3, weight=0, minsize=65)   # Status bar
        self.root.grid_columnconfigure(0, weight=1)

    # ═══════════════════════════════════════════════════════════════════════
    #  LAYOUT CREATION
    # ═══════════════════════════════════════════════════════════════════════

    def _create_layout(self):
        """Create the full layout."""
        self._create_header()
        self._create_chat_area()
        self._create_text_input()
        self._create_status_bar()

    # ─── Header ──────────────────────────────────────────────────────────

    def _create_header(self):
        """Create glassmorphism-inspired header."""
        header = ctk.CTkFrame(
            self.root,
            fg_color=COLORS["bg_header"],
            corner_radius=0,
            border_width=0
        )
        header.grid(row=0, column=0, sticky="nsew")
        header.grid_columnconfigure(1, weight=1)

        # ── Left: Orb + Title ──
        left_frame = ctk.CTkFrame(header, fg_color="transparent")
        left_frame.grid(row=0, column=0, sticky="w", padx=25, pady=18)

        # Status orb (animated circle)
        self.orb_frame = ctk.CTkFrame(
            left_frame,
            width=48, height=48,
            corner_radius=24,
            fg_color=COLORS["accent_cyan"],
            border_width=2,
            border_color=COLORS["accent_blue"]
        )
        self.orb_frame.pack(side="left", padx=(0, 15))
        self.orb_frame.pack_propagate(False)

        orb_label = ctk.CTkLabel(
            self.orb_frame,
            text="M",
            font=("SF Pro Display", 20, "bold") if self._font_exists("SF Pro Display")
                 else ("Helvetica", 20, "bold"),
            text_color="#ffffff"
        )
        orb_label.place(relx=0.5, rely=0.5, anchor="center")

        # Title stack
        title_stack = ctk.CTkFrame(left_frame, fg_color="transparent")
        title_stack.pack(side="left")

        title = ctk.CTkLabel(
            title_stack,
            text="M I N D",
            font=("SF Pro Display", 28, "bold") if self._font_exists("SF Pro Display")
                 else ("Helvetica", 28, "bold"),
            text_color=COLORS["accent_cyan"]
        )
        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            title_stack,
            text="Modular Intelligent Natural Dialogue",
            font=("SF Pro Text", 11) if self._font_exists("SF Pro Text")
                 else ("Helvetica", 11),
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w")

        # ── Right: Status badge ──
        self.status_badge = ctk.CTkFrame(
            header,
            fg_color=COLORS["bg_panel"],
            corner_radius=20,
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        self.status_badge.grid(row=0, column=2, sticky="e", padx=25, pady=18)

        self.status_dot = ctk.CTkLabel(
            self.status_badge,
            text="●",
            font=("Helvetica", 14),
            text_color=COLORS["accent_green"]
        )
        self.status_dot.pack(side="left", padx=(15, 5), pady=10)

        self.status_label = ctk.CTkLabel(
            self.status_badge,
            text="READY",
            font=("SF Mono", 11, "bold") if self._font_exists("SF Mono")
                 else ("Courier", 11, "bold"),
            text_color=COLORS["accent_green"]
        )
        self.status_label.pack(side="left", padx=(0, 15), pady=10)

        # ── Divider line ──
        divider = ctk.CTkFrame(
            self.root,
            fg_color=COLORS["accent_cyan"],
            height=1,
            corner_radius=0
        )
        divider.place(relx=0.02, rely=0, relwidth=0.96, y=89)

    # ─── Chat Area ───────────────────────────────────────────────────────

    def _create_chat_area(self):
        """Create the scrollable chat display."""
        chat_container = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )
        chat_container.grid(row=1, column=0, sticky="nsew", padx=20, pady=(12, 5))
        chat_container.grid_rowconfigure(0, weight=1)
        chat_container.grid_columnconfigure(0, weight=1)

        self.chat_scroll = ctk.CTkScrollableFrame(
            chat_container,
            fg_color=COLORS["bg_secondary"],
            border_color=COLORS["border_subtle"],
            border_width=1,
            corner_radius=14,
            scrollbar_button_color=COLORS["bg_panel"],
            scrollbar_button_hover_color=COLORS["accent_cyan"]
        )
        self.chat_scroll.grid(row=0, column=0, sticky="nsew")
        self.chat_scroll.grid_columnconfigure(0, weight=1)

        self.messages = []

        # Welcome message
        self._add_bubble("System", "🚀 MIND initialized — type a message or click Speak", "system")

    def _add_bubble(self, sender: str, text: str, msg_type: str):
        """
        Add a styled message bubble to the chat.

        Args:
            sender: Display name of the sender
            text: Message content
            msg_type: 'user', 'mind', or 'system'
        """
        row_idx = self.message_count
        self.message_count += 1

        # ── Container ──
        container = ctk.CTkFrame(self.chat_scroll, fg_color="transparent")
        container.grid(row=row_idx, column=0, sticky="ew", pady=6, padx=8)
        container.grid_columnconfigure(0, weight=1)

        # ── Determine style ──
        if msg_type == "user":
            bg = COLORS["bubble_user_bg"]
            border = COLORS["bubble_user_border"]
            text_col = COLORS["accent_cyan"]
            label_col = COLORS["accent_blue"]
            anchor = "e"
            icon = "👤"
            max_width = 520
        elif msg_type == "mind":
            bg = COLORS["bubble_mind_bg"]
            border = COLORS["bubble_mind_border"]
            text_col = COLORS["accent_green"]
            label_col = "#00b36b"
            anchor = "w"
            icon = "🤖"
            max_width = 520
        else:  # system
            bg = COLORS["bubble_system_bg"]
            border = COLORS["bubble_system_border"]
            text_col = COLORS["text_secondary"]
            label_col = COLORS["text_dim"]
            anchor = "w"
            icon = "⚙️"
            max_width = 600

        # ── Bubble ──
        bubble = ctk.CTkFrame(
            container,
            fg_color=bg,
            border_color=border,
            border_width=1,
            corner_radius=12
        )
        bubble.grid(row=0, column=0, sticky=anchor, padx=6)

        # ── Header row: icon + sender + timestamp ──
        header = ctk.CTkFrame(bubble, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=14, pady=(10, 2))

        sender_lbl = ctk.CTkLabel(
            header,
            text=f"{icon}  {sender}",
            font=("Helvetica", 10, "bold"),
            text_color=label_col
        )
        sender_lbl.pack(side="left")

        time_str = datetime.now().strftime("%H:%M")
        time_lbl = ctk.CTkLabel(
            header,
            text=time_str,
            font=("Helvetica", 9),
            text_color=COLORS["text_dim"]
        )
        time_lbl.pack(side="right", padx=(10, 0))

        # ── Message text ──
        msg_lbl = ctk.CTkLabel(
            bubble,
            text=text,
            font=("Helvetica", 12),
            text_color=text_col,
            wraplength=max_width,
            justify="left",
            anchor="w"
        )
        msg_lbl.grid(row=1, column=0, sticky="ew", padx=14, pady=(2, 12))

        self.messages.append(bubble)

        # Scroll to bottom
        try:
            self.chat_scroll._parent_canvas.yview_moveto(1.0)
        except Exception:
            pass

    # ─── Text Input ──────────────────────────────────────────────────────

    def _create_text_input(self):
        """Create the bottom text input bar."""
        input_bar = ctk.CTkFrame(
            self.root,
            fg_color=COLORS["bg_panel"],
            corner_radius=0,
            border_width=0
        )
        input_bar.grid(row=2, column=0, sticky="nsew", padx=0, pady=0)
        input_bar.grid_columnconfigure(1, weight=1)

        # ── Type hint label ──
        hint = ctk.CTkLabel(
            input_bar,
            text="💬",
            font=("Helvetica", 18),
            text_color=COLORS["text_dim"]
        )
        hint.grid(row=0, column=0, padx=(20, 8), pady=12)

        # ── Text entry ──
        self.text_entry = ctk.CTkEntry(
            input_bar,
            placeholder_text="Type your message here…  (Press Enter to send)",
            font=("Helvetica", 13),
            fg_color=COLORS["bg_input"],
            text_color=COLORS["text_primary"],
            placeholder_text_color=COLORS["text_dim"],
            border_color=COLORS["border_subtle"],
            border_width=1,
            corner_radius=10,
            height=38
        )
        self.text_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=12)
        self.text_entry.bind("<Return>", self._handle_text_submit)

        # ── Send button ──
        self.send_btn = ctk.CTkButton(
            input_bar,
            text="Send ➤",
            command=self._handle_send_click,
            fg_color=COLORS["accent_blue"],
            hover_color=COLORS["accent_cyan"],
            text_color="#ffffff",
            font=("Helvetica", 12, "bold"),
            corner_radius=10,
            width=90,
            height=38
        )
        self.send_btn.grid(row=0, column=2, padx=(5, 20), pady=12)

    def _handle_text_submit(self, event=None):
        """Handle Enter key press in text entry."""
        text = self.text_entry.get().strip()
        if text:
            self.text_entry.delete(0, "end")
            # Show it in chat immediately
            self._add_bubble("You", text, "user")
            # Trigger callback
            if self.on_text_submit:
                self.on_text_submit(text)

    def _handle_send_click(self):
        """Handle Send button click."""
        self._handle_text_submit()

    # ─── Status Bar ──────────────────────────────────────────────────────

    def _create_status_bar(self):
        """Create the bottom status bar with controls."""
        bar = ctk.CTkFrame(
            self.root,
            fg_color=COLORS["bg_header"],
            corner_radius=0
        )
        bar.grid(row=3, column=0, sticky="nsew")
        bar.grid_columnconfigure(1, weight=1)

        # ── Top divider ──
        div = ctk.CTkFrame(bar, fg_color=COLORS["border_subtle"], height=1)
        div.place(relx=0, rely=0, relwidth=1)

        # ── Left: Waveform ──
        wave_container = ctk.CTkFrame(bar, fg_color="transparent")
        wave_container.grid(row=0, column=0, padx=20, pady=14)

        self.wave_bars = []
        for i in range(7):
            lbl = ctk.CTkLabel(
                wave_container,
                text="│",
                font=("Helvetica", 16),
                text_color=COLORS["accent_cyan"],
                width=8
            )
            lbl.pack(side="left", padx=1)
            self.wave_bars.append(lbl)

        # ── Center: Status message ──
        self.bottom_status = ctk.CTkLabel(
            bar,
            text="Ready — click Speak or type a message",
            font=("Helvetica", 11),
            text_color=COLORS["text_secondary"]
        )
        self.bottom_status.grid(row=0, column=1, sticky="w", padx=10, pady=14)

        # ── Right: Buttons ──
        btn_frame = ctk.CTkFrame(bar, fg_color="transparent")
        btn_frame.grid(row=0, column=2, sticky="e", padx=20, pady=14)

        # Speak button
        self.speak_button = ctk.CTkButton(
            btn_frame,
            text="🎤  Speak",
            command=self._on_speak_click,
            fg_color=COLORS["bg_panel"],
            hover_color=COLORS["accent_blue"],
            text_color=COLORS["accent_cyan"],
            border_color=COLORS["accent_cyan"],
            border_width=1,
            font=("Helvetica", 11, "bold"),
            corner_radius=10,
            width=110,
            height=36
        )
        self.speak_button.pack(side="left", padx=4)

        # Stop button
        self.stop_button = ctk.CTkButton(
            btn_frame,
            text="⏹  Stop",
            command=self._on_stop_click,
            fg_color=COLORS["bg_panel"],
            hover_color=COLORS["accent_red"],
            text_color=COLORS["accent_red"],
            border_color=COLORS["accent_red"],
            border_width=1,
            font=("Helvetica", 11, "bold"),
            corner_radius=10,
            width=100,
            height=36,
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=4)

        # Clear Chat button
        clear_btn = ctk.CTkButton(
            btn_frame,
            text="🗑  Clear",
            command=self._clear_chat,
            fg_color="transparent",
            hover_color=COLORS["bg_panel"],
            text_color=COLORS["text_dim"],
            font=("Helvetica", 10),
            corner_radius=8,
            width=80,
            height=36
        )
        clear_btn.pack(side="left", padx=(8, 0))

    # ═══════════════════════════════════════════════════════════════════════
    #  BUTTON HANDLERS
    # ═══════════════════════════════════════════════════════════════════════

    def _on_speak_click(self):
        if self.on_speak_click:
            self.on_speak_click()

    def _on_stop_click(self):
        if self.on_stop_click:
            self.on_stop_click()

    def _clear_chat(self):
        """Clear all messages from chat."""
        for widget in self.chat_scroll.winfo_children():
            widget.destroy()
        self.messages.clear()
        self.message_count = 0
        self._add_bubble("System", "💬 Chat cleared", "system")

    # ═══════════════════════════════════════════════════════════════════════
    #  PUBLIC API — Thread-safe message methods
    # ═══════════════════════════════════════════════════════════════════════

    def add_user_message(self, message: str):
        """Thread-safe: Add a user message to chat."""
        self.message_queue.put(("user", message))

    def add_mind_response(self, response: str):
        """Thread-safe: Add a MIND response to chat."""
        self.message_queue.put(("mind", response))

    def add_system_message(self, message: str):
        """Thread-safe: Add a system message to chat."""
        self.message_queue.put(("system", message))

    def set_listening(self, is_listening: bool):
        """Update listening state with visual feedback."""
        self.is_listening = is_listening
        if is_listening:
            self.status_label.configure(text="LISTENING", text_color=COLORS["accent_orange"])
            self.status_dot.configure(text_color=COLORS["accent_orange"])
            self.bottom_status.configure(text="🎤 Listening — speak your command…")
            self.orb_frame.configure(fg_color=COLORS["accent_orange"],
                                     border_color=COLORS["accent_orange"])
            self.speak_button.configure(state="disabled")
            self.stop_button.configure(state="normal")
        else:
            self._set_ready_state()

    def set_thinking(self, is_thinking: bool):
        """Update thinking state with visual feedback."""
        self.is_thinking = is_thinking
        if is_thinking:
            self.status_label.configure(text="THINKING", text_color=COLORS["accent_purple"])
            self.status_dot.configure(text_color=COLORS["accent_purple"])
            self.bottom_status.configure(text="🤖 Processing your request…")
            self.orb_frame.configure(fg_color=COLORS["accent_purple"],
                                     border_color=COLORS["accent_purple"])
            self.speak_button.configure(state="disabled")
            self.stop_button.configure(state="disabled")
        else:
            self._set_ready_state()

    def _set_ready_state(self):
        """Reset all indicators to ready state."""
        self.status_label.configure(text="READY", text_color=COLORS["accent_green"])
        self.status_dot.configure(text_color=COLORS["accent_green"])
        self.bottom_status.configure(text="Ready — click Speak or type a message")
        self.orb_frame.configure(fg_color=COLORS["accent_cyan"],
                                 border_color=COLORS["accent_blue"])
        self.speak_button.configure(state="normal")
        self.stop_button.configure(state="disabled")

    # ═══════════════════════════════════════════════════════════════════════
    #  ANIMATION LOOP
    # ═══════════════════════════════════════════════════════════════════════

    def _start_animation_loop(self):
        """Start the main animation/queue-processing loop."""

        def tick():
            self.animation_frame += 1

            # ── Process queued messages ──
            try:
                while True:
                    sender, message = self.message_queue.get_nowait()
                    if sender == "user":
                        self._add_bubble("You", message, "user")
                    elif sender == "mind":
                        self._add_bubble("MIND", message, "mind")
                    else:
                        self._add_bubble("System", message, "system")
            except queue.Empty:
                pass

            # ── Waveform animation ──
            if self.is_listening:
                self._wave_phase += 0.12
                for i, bar in enumerate(self.wave_bars):
                    h = abs(math.sin(self._wave_phase + i * 0.7))
                    if h > 0.7:
                        bar.configure(text="█", text_color=COLORS["accent_orange"])
                    elif h > 0.4:
                        bar.configure(text="▄", text_color=COLORS["accent_orange"])
                    else:
                        bar.configure(text="▁", text_color=COLORS["accent_orange"])
            elif self.is_thinking:
                self._wave_phase += 0.08
                for i, bar in enumerate(self.wave_bars):
                    h = abs(math.sin(self._wave_phase + i * 0.5))
                    if h > 0.5:
                        bar.configure(text="●", text_color=COLORS["accent_purple"])
                    else:
                        bar.configure(text="○", text_color=COLORS["accent_purple"])
            else:
                for bar in self.wave_bars:
                    bar.configure(text="│", text_color=COLORS["border_subtle"])

            # ── Orb pulse ──
            self._orb_pulse_phase += 0.06
            pulse = 0.7 + 0.3 * math.sin(self._orb_pulse_phase)
            if self.is_listening:
                r = int(255 * pulse)
                g = int(159 * pulse)
                b = int(67 * pulse)
                self.orb_frame.configure(fg_color=f"#{r:02x}{g:02x}{b:02x}")
            elif self.is_thinking:
                r = int(124 * pulse)
                g = int(58 * pulse)
                b = int(237 * pulse)
                self.orb_frame.configure(fg_color=f"#{r:02x}{g:02x}{b:02x}")

            # Schedule next tick
            self.root.after(self.update_interval, tick)

        tick()

    # ═══════════════════════════════════════════════════════════════════════
    #  UTILITY
    # ═══════════════════════════════════════════════════════════════════════

    @staticmethod
    def _font_exists(font_name: str) -> bool:
        """Check if a font is available (best-effort)."""
        try:
            import tkinter.font as tkfont
            available = tkfont.families()
            return font_name in available
        except Exception:
            return False

    def show(self):
        """Display the GUI (blocks on mainloop)."""
        self.root.mainloop()

    def quit(self):
        """Close the GUI."""
        self.root.quit()


# ═══════════════════════════════════════════════════════════════════════════
#  STANDALONE DEMO
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=== MIND Premium GUI Demo ===\n")

    def on_demo_text(text):
        """Demo text handler — echo the message back."""
        print(f"[Demo] Text submitted: {text}")
        # Simulate thinking
        gui.set_thinking(True)
        gui.add_system_message(f"Processing: {text}")

        def respond():
            import time
            time.sleep(1.5)
            gui.set_thinking(False)
            gui.add_mind_response(f"You said: \"{text}\" — I'm in demo mode! Add an OpenAI API key for real responses.")

        threading.Thread(target=respond, daemon=True).start()

    def on_demo_speak():
        print("[Demo] Speak clicked")
        gui.set_listening(True)
        gui.add_system_message("🎤 Listening… (demo — will timeout in 3s)")

        def stop_listening():
            import time
            time.sleep(3)
            gui.set_listening(False)
            gui.add_system_message("No speech detected — try typing instead!")

        threading.Thread(target=stop_listening, daemon=True).start()

    def on_demo_stop():
        print("[Demo] Stop clicked")
        gui.set_listening(False)
        gui.add_system_message("⏹ Stopped listening")

    gui = ModernMINDGUI(
        on_speak_click=on_demo_speak,
        on_stop_click=on_demo_stop,
        on_text_submit=on_demo_text
    )

    # Add some demo messages
    gui.add_system_message("✨ Welcome to MIND — your AI voice assistant")
    gui.add_system_message("💡 Type a message below or click 🎤 Speak to use voice")

    gui.show()
