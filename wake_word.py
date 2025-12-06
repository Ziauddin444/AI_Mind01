"""
Wake Word Detection Module

Detects wake words (like "Hey MIND") to activate the voice assistant.
Uses speech recognition to continuously listen for wake words.
"""

import logging
from typing import Optional, Callable
import speech_recognition as sr


logger = logging.getLogger(__name__)


class WakeWordDetector:
    """Detects wake words like 'Hey MIND' to activate the assistant."""
    
    # List of acceptable wake word variations
    WAKE_WORDS = [
        "hey mind",
        "hey mind",
        "hi mind",
        "hello mind",
        "mind",
        "ok mind",
        "activate",
        "wake up",
    ]
    
    def __init__(self, on_wake_word: Optional[Callable] = None, sensitivity: float = 0.8):
        """
        Initialize wake word detector.
        
        Args:
            on_wake_word: Callback function to call when wake word detected
            sensitivity: How strict to match wake words (0.0-1.0, higher = stricter)
        """
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000  # Adjust for background noise
        self.on_wake_word = on_wake_word
        self.sensitivity = sensitivity
        self.is_listening = False
        
    def detect_wake_word(self, audio_text: str) -> bool:
        """
        Check if audio text contains a wake word.
        
        Args:
            audio_text: Recognized text from speech
            
        Returns:
            True if wake word detected, False otherwise
        """
        if not audio_text:
            return False
        
        text_lower = audio_text.lower().strip()
        
        # Check for exact matches
        for wake_word in self.WAKE_WORDS:
            if wake_word in text_lower:
                logger.info(f"✅ Wake word detected: '{wake_word}' in '{text_lower}'")
                return True
        
        logger.debug(f"No wake word found in: '{text_lower}'")
        return False
    
    def listen_for_wake_word(self) -> Optional[str]:
        """
        Listen continuously for wake word.
        
        Returns:
            Recognized text if wake word detected, None otherwise
        """
        try:
            with sr.Microphone() as source:
                # Adjust for ambient noise (quick)
                try:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.2)
                except:
                    pass
                
                # Listen with timeout - shorter timeout to avoid blocking
                try:
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=1.5)
                except sr.WaitTimeoutError:
                    # No audio detected, this is normal - just return None
                    return None
            
            try:
                # Use Google Speech Recognition
                text = self.recognizer.recognize_google(audio)
                logger.debug(f"Heard: '{text}'")
                
                # Check if it's the wake word
                if self.detect_wake_word(text):
                    logger.info("✅ Wake word activated!")
                    if self.on_wake_word:
                        self.on_wake_word()
                    return text
                
                return None
                
            except sr.UnknownValueError:
                # Could not understand audio, this is normal
                return None
            except sr.RequestError as e:
                logger.debug(f"Could not request results: {str(e)[:50]}")
                return None
                
        except sr.MicrophoneError as e:
            logger.debug(f"Microphone error: {str(e)[:50]}")
            return None
        except Exception as e:
            logger.debug(f"Wake word detection error: {str(e)[:50]}")
            return None
    
    def listen_continuously(self, stop_event=None) -> bool:
        """
        Listen continuously for wake word in background.
        
        Args:
            stop_event: Threading event to stop listening
            
        Returns:
            True if wake word detected, False if stopped
        """
        self.is_listening = True
        attempt = 0
        max_attempts_before_reset = 5
        consecutive_errors = 0
        max_consecutive_errors = 3
        
        while self.is_listening:
            # Check if stop event is set
            if stop_event and stop_event.is_set():
                logger.info("Wake word listener stopped")
                break
            
            attempt += 1
            if attempt % max_attempts_before_reset == 0:
                logger.debug("🔄 Resetting microphone connection...")
                # Reset recognizer after several attempts
                self.recognizer = sr.Recognizer()
            
            try:
                result = self.listen_for_wake_word()
                consecutive_errors = 0  # Reset error count on success
                
                if result:
                    self.is_listening = False
                    return True
            
            except Exception as e:
                consecutive_errors += 1
                if consecutive_errors == 1:  # Only log once per error streak
                    logger.debug(f"Wake word detection attempt {attempt}: {str(e)[:50]}")
                
                if consecutive_errors >= max_consecutive_errors:
                    logger.warning(f"⚠️ Wake word detector: Multiple consecutive errors. Restarting...")
                    consecutive_errors = 0
                    try:
                        self.recognizer = sr.Recognizer()
                    except:
                        pass
        
        return False
    
    def stop(self):
        """Stop listening for wake word."""
        self.is_listening = False
        logger.info("Wake word detector stopped")


def test_wake_word_detection():
    """Test wake word detection."""
    print("=== Wake Word Detection Test ===\n")
    
    detector = WakeWordDetector()
    
    # Test 1: Text matching
    print("Test 1: Text Matching")
    test_texts = [
        "hey mind what time is it",
        "hi there",
        "hello mind",
        "okay mind open google",
        "just some random text",
    ]
    
    for text in test_texts:
        result = detector.detect_wake_word(text)
        status = "✅ Wake word found" if result else "❌ No wake word"
        print(f"  '{text}' → {status}")
    
    print("\nTest 2: Live Detection")
    print("Say 'Hey MIND' into your microphone...")
    
    def on_detected():
        print("🎉 Wake word activated!")
    
    detector.on_wake_word = on_detected
    detector.listen_for_wake_word()


if __name__ == "__main__":
    test_wake_word_detection()
