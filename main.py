"""
MIND - Main orchestrator that integrates all components.

This module provides the MIND class which coordinates:
- Listen (ears.py) - Speech recognition
- Think (brain.py) - LLM processing  
- Speak (voice.py) - Text-to-speech
- Act (skills.py) - Command execution
"""

import logging
import sys
from typing import Optional

# Import all the modules
from ears import listen
from brain import BrainConfig, initialize_brain, think
from voice import speak
from skills import (
    tell_time, tell_date, open_website, open_google, open_youtube,
    get_system_info, take_screenshot, tell_datetime
)
from wake_word import WakeWordDetector


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MIND:
    """
    MIND Voice Assistant - Integrates Listen, Think, Speak, Act.
    
    Main orchestrator that coordinates all components of the voice assistant.
    """
    
    def __init__(self):
        """Initialize MIND assistant with all components."""
        self.logger = logger
        self.is_running = False
        
        # Initialize brain/LLM
        self.logger.info("Initializing brain (LLM)...")
        self.brain_config = BrainConfig()
        initialize_brain()
        
        self.logger.info("✅ MIND initialized successfully")
    
    def listen(self) -> Optional[str]:
        """
        Step 1: Listen to user input via microphone.
        
        Returns:
            Recognized text or None if no input
        """
        try:
            self.logger.info("Listening for input...")
            text = listen()
            if text:
                self.logger.info(f"Heard: {text}")
            return text
        except Exception as e:
            self.logger.error(f"Error listening: {e}")
            return None
    
    def think(self, user_input: str) -> Optional[str]:
        """
        Step 2: Process user input with LLM.
        
        Args:
            user_input: Text to process
            
        Returns:
            LLM response or None if error
        """
        try:
            self.logger.info("Thinking about response...")
            response = think(user_input)
            if response:
                self.logger.info(f"Response: {response}")
            return response
        except Exception as e:
            self.logger.error(f"Error thinking: {e}")
            return None
    
    def speak(self, text: str) -> bool:
        """
        Step 3: Speak the response.
        
        Args:
            text: Text to speak
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info("Speaking...")
            speak(text)
            return True
        except Exception as e:
            self.logger.error(f"Error speaking: {e}")
            return False
    
    def act(self, user_input: str) -> Optional[str]:
        """
        Step 4: Execute skills/actions based on user input.
        
        Args:
            user_input: User's command
            
        Returns:
            Result of skill execution or None if no skill matched
        """
        try:
            self.logger.info("Checking for skills to execute...")
            user_lower = user_input.lower()
            
            # Check for various skill patterns
            if any(word in user_lower for word in ["time", "what time", "current time"]):
                result = tell_time()
                if result:
                    return result
            
            if any(word in user_lower for word in ["date", "what date", "today"]):
                result = tell_date()
                if result:
                    return result
            
            if any(word in user_lower for word in ["system", "info", "information"]):
                info = get_system_info()
                if info:
                    return f"You're running {info.get('system', 'Unknown')} on a {info.get('processor', 'Unknown')} processor."
            
            if "screenshot" in user_lower or "screen shot" in user_lower:
                result = take_screenshot()
                if result:
                    return f"Screenshot saved to {result}"
            
            if any(word in user_lower for word in ["open google", "search google"]):
                query = user_input.replace("search", "").replace("open google", "").strip()
                if open_google(query):
                    return f"Opened Google search for {query}"
            
            if "open" in user_lower and "youtube" in user_lower:
                query = user_input.replace("open youtube", "").replace("youtube", "").strip()
                if open_youtube(query):
                    return f"Opened YouTube{' for ' + query if query else ''}"
            
            # No skill matched
            return None
            
        except Exception as e:
            self.logger.error(f"Error executing skill: {e}")
            return None
    
    def shutdown(self):
        """Gracefully shutdown MIND."""
        self.logger.info("Shutting down MIND...")
        self.is_running = False
        self.logger.info("MIND offline")


def main():
    """Simple voice-only test of MIND."""
    try:
        print("Starting MIND Voice Assistant...")
        mind = MIND()
        mind.is_running = True
        
        print("\n✨ MIND is ready! Say 'exit' or 'quit' to stop.\n")
        
        while mind.is_running:
            # Listen
            print("\n[Listening...]")
            user_input = mind.listen()
            
            if not user_input:
                print("[No input detected]")
                continue
            
            # Check for exit commands
            if user_input.lower() in ["stop", "exit", "quit", "bye", "goodbye"]:
                print("Goodbye!")
                break
            
            print(f"[You said]: {user_input}")
            
            # Act (check for skills first)
            action_result = mind.act(user_input)
            
            if action_result:
                # A skill was executed
                print(f"[Action]: {action_result}")
                mind.speak(action_result)
            else:
                # Use LLM for chat
                response = mind.think(user_input)
                
                if not response:
                    error_msg = "Sorry, I had trouble processing that."
                    print(f"[Error]: {error_msg}")
                    mind.speak(error_msg)
                    continue
                
                print(f"[MIND responds]: {response}")
                mind.speak(response)
        
        mind.shutdown()
        
    except KeyboardInterrupt:
        print("\n[Interrupted by user]")
        sys.exit(0)
    except Exception as e:
        print(f"[Fatal error]: {e}")
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
