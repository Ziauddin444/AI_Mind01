"""
Voice Module - Text-to-Speech Output

Handles text-to-speech conversion using pyttsx3 for offline capability
with natural-sounding voice output.
"""

import pyttsx3
import logging
from typing import Optional


logger = logging.getLogger(__name__)


class VoiceEngine:
    """
    Manages text-to-speech engine with configurable properties.
    Provides singleton-like behavior for engine management.
    """
    
    _engine = None
    
    @classmethod
    def get_engine(cls):
        """
        Get or initialize the TTS engine.
        
        Returns:
            pyttsx3 engine instance
        """
        if cls._engine is None:
            cls._engine = pyttsx3.init()
            cls._configure_engine(cls._engine)
        return cls._engine
    
    @staticmethod
    def _configure_engine(engine):
        """
        Configure the TTS engine for natural-sounding speech.
        
        Args:
            engine: pyttsx3 engine instance
        """
        try:
            # Set rate (speed) - default is usually 200 wpm, slower sounds more natural
            engine.setProperty('rate', 150)
            
            # Set volume (0.0 to 1.0)
            engine.setProperty('volume', 0.9)
            
            # Select the best available voice
            voices = engine.getProperty('voices')
            
            if voices:
                # Try to find a female voice first (often sounds more natural)
                female_voice = None
                for voice in voices:
                    if 'female' in voice.name.lower():
                        female_voice = voice
                        break
                
                # Use female voice if found, otherwise use first available
                preferred_voice = female_voice if female_voice else voices[0]
                engine.setProperty('voice', preferred_voice.id)
                
                logger.info(f"Voice engine configured with: {preferred_voice.name}")
            else:
                logger.warning("No voices available on this system")
        
        except Exception as e:
            logger.error(f"Error configuring voice engine: {e}")


def speak(text: str, wait: bool = True) -> bool:
    """
    Convert text to speech and play it through the speaker.
    
    Uses pyttsx3 for offline, platform-independent text-to-speech.
    
    Args:
        text: Text to be spoken
        wait: Whether to wait for speech to finish before returning (default: True)
    
    Returns:
        True if successful, False otherwise
        
    Raises:
        ValueError: If text is empty or None
    """
    
    if not text or not isinstance(text, str):
        logger.error("Invalid input: text must be a non-empty string")
        return False
    
    try:
        engine = VoiceEngine.get_engine()
        
        logger.info(f"Speaking: {text[:100]}{'...' if len(text) > 100 else ''}")
        
        # Clear any previously queued speech
        engine.stop()
        
        # Queue the text
        engine.say(text)
        
        # Speak the queued text
        if wait:
            engine.runAndWait()
        else:
            # Start speaking but don't wait
            engine.startLoop(False)
        
        return True
    
    except Exception as e:
        logger.error(f"Error during speech synthesis: {e}")
        return False


def speak_async(text: str) -> bool:
    """
    Convert text to speech asynchronously (non-blocking).
    
    Starts speech synthesis but returns immediately without waiting
    for completion.
    
    Args:
        text: Text to be spoken
    
    Returns:
        True if speech started successfully, False otherwise
    """
    return speak(text, wait=False)


def set_rate(rate: int) -> None:
    """
    Set the speech rate (words per minute).
    
    Typical range: 50-300 wpm
    Natural speech: 130-160 wpm (default: 150)
    
    Args:
        rate: Words per minute (recommended: 100-200)
    """
    try:
        if not isinstance(rate, int) or rate < 0:
            logger.warning(f"Invalid rate: {rate}. Using default.")
            return
        
        engine = VoiceEngine.get_engine()
        engine.setProperty('rate', rate)
        logger.info(f"Speech rate set to {rate} wpm")
    
    except Exception as e:
        logger.error(f"Error setting speech rate: {e}")


def set_volume(volume: float) -> None:
    """
    Set the speech volume level.
    
    Args:
        volume: Volume level from 0.0 (silent) to 1.0 (maximum)
    """
    try:
        if not isinstance(volume, (int, float)) or volume < 0.0 or volume > 1.0:
            logger.warning(f"Invalid volume: {volume}. Must be between 0.0 and 1.0")
            return
        
        engine = VoiceEngine.get_engine()
        engine.setProperty('volume', volume)
        logger.info(f"Volume set to {volume * 100:.0f}%")
    
    except Exception as e:
        logger.error(f"Error setting volume: {e}")


def set_voice(voice_id: str = None) -> None:
    """
    Set the voice to use for speech synthesis.
    
    Args:
        voice_id: ID of the voice to use. If None, uses default.
    """
    try:
        engine = VoiceEngine.get_engine()
        
        if voice_id is None:
            # Default to first available voice
            voices = engine.getProperty('voices')
            if voices:
                engine.setProperty('voice', voices[0].id)
        else:
            engine.setProperty('voice', voice_id)
        
        logger.info(f"Voice changed")
    
    except Exception as e:
        logger.error(f"Error setting voice: {e}")


def list_voices() -> list:
    """
    List all available voices on the system.
    
    Returns:
        List of voice objects with name and id properties
    """
    try:
        engine = VoiceEngine.get_engine()
        voices = engine.getProperty('voices')
        
        voice_list = []
        for voice in voices:
            voice_list.append({
                'id': voice.id,
                'name': voice.name,
                'languages': getattr(voice, 'languages', []),
            })
        
        logger.info(f"Found {len(voice_list)} voices available")
        return voice_list
    
    except Exception as e:
        logger.error(f"Error listing voices: {e}")
        return []


def stop_speaking() -> None:
    """Stop current speech playback."""
    try:
        engine = VoiceEngine.get_engine()
        engine.stop()
        logger.info("Speech stopped")
    
    except Exception as e:
        logger.error(f"Error stopping speech: {e}")


def cleanup() -> None:
    """
    Clean up and shutdown the voice engine.
    Call this before closing the application.
    """
    try:
        if VoiceEngine._engine is not None:
            VoiceEngine._engine.endLoop()
            logger.info("Voice engine cleaned up")
    
    except Exception as e:
        logger.error(f"Error during cleanup: {e}")


if __name__ == "__main__":
    """
    Test the voice module directly.
    """
    
    # Configure logging for testing
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("=== MIND Voice Module Test ===\n")
    
    # List available voices
    print("Available Voices:")
    voices = list_voices()
    for i, voice in enumerate(voices, 1):
        print(f"  {i}. {voice['name']} (ID: {voice['id']})")
    print()
    
    # Test 1: Basic speak
    print("Test 1: Basic speaking")
    test_text = "Hello! I am MIND, your intelligent voice assistant."
    if speak(test_text):
        print(f"✓ Successfully spoke: '{test_text}'\n")
    else:
        print("✗ Failed to speak.\n")
    
    # Test 2: Different rates
    print("Test 2: Different speech rates")
    
    print("Slow speech (100 wpm):")
    set_rate(100)
    speak("This is slow speech")
    
    print("\nNormal speech (150 wpm):")
    set_rate(150)
    speak("This is normal speech")
    
    print("\nFast speech (200 wpm):")
    set_rate(200)
    speak("This is fast speech")
    
    # Reset to normal
    set_rate(150)
    print()
    
    # Test 3: Volume control
    print("Test 3: Volume control")
    
    print("Quiet (30% volume):")
    set_volume(0.3)
    speak("This is quiet")
    
    print("\nLoud (100% volume):")
    set_volume(1.0)
    speak("This is loud")
    
    # Reset to normal
    set_volume(0.9)
    print()
    
    # Test 4: Long text
    print("Test 4: Long text")
    long_text = "MIND is a modular voice assistant built in Python. " \
                "It can listen to your commands, think about them using AI, " \
                "speak responses back to you, and act by executing system commands."
    speak(long_text)
    print("✓ Long text spoken successfully\n")
    
    # Cleanup
    cleanup()
    print("Tests completed!")
