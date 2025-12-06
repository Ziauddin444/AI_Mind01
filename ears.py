"""
Ears Module - Microphone Input and Speech Recognition

Handles audio capture from the microphone and converts it to text
using the SpeechRecognition library with Google Speech Recognition API.
"""

import speech_recognition as sr
import logging
from typing import Optional


logger = logging.getLogger(__name__)


def listen(language: str = "en-US", timeout: int = 10, phrase_time_limit: int = None) -> Optional[str]:
    """
    Listen to microphone input and convert audio to text.
    
    Uses Google Speech Recognition API (via SpeechRecognition library)
    to convert spoken words into text.
    
    Args:
        language: Language code for recognition (default: "en-US")
        timeout: Maximum time to listen in seconds (default: 10)
        phrase_time_limit: Maximum phrase duration in seconds (default: None - no limit)
    
    Returns:
        Recognized text as string, or None if recognition failed
        
    Raises:
        sr.MicrophoneError: If microphone is not available
        sr.RequestError: If there's an issue with the recognition service
    """
    
    recognizer = sr.Recognizer()
    
    try:
        # Use default microphone as the audio source
        with sr.Microphone() as source:
            logger.info("Listening for audio input...")
            
            # Adjust for ambient noise
            try:
                recognizer.adjust_for_ambient_noise(source, duration=1)
            except Exception as e:
                logger.warning(f"Could not adjust for ambient noise: {e}")
            
            # Capture audio from the microphone
            try:
                audio = recognizer.listen(
                    source, 
                    timeout=timeout, 
                    phrase_time_limit=phrase_time_limit
                )
            except sr.WaitTimeoutError:
                logger.warning("Timeout: No audio detected within the specified time.")
                return None
        
        # Attempt to recognize the audio
        logger.info("Processing audio...")
        try:
            text = recognizer.recognize_google(audio, language=language)
            logger.info(f"Recognized text: {text}")
            return text
            
        except sr.UnknownValueError:
            logger.warning("Could not understand the audio. Please speak clearly and try again.")
            return None
            
        except sr.RequestError as e:
            logger.error(f"Error with speech recognition service: {e}")
            return None
    
    except sr.MicrophoneError as e:
        logger.error(f"Microphone error: {e}. Ensure microphone is connected and configured.")
        raise
    
    except Exception as e:
        logger.error(f"Unexpected error during listening: {e}")
        return None


def listen_with_retry(
    max_attempts: int = 3, 
    language: str = "en-US", 
    timeout: int = 10
) -> Optional[str]:
    """
    Listen to microphone with automatic retry on failure.
    
    Attempts to listen and recognize audio multiple times if initial
    attempts fail due to unrecognized audio.
    
    Args:
        max_attempts: Maximum number of listening attempts (default: 3)
        language: Language code for recognition (default: "en-US")
        timeout: Maximum listening time per attempt in seconds (default: 10)
    
    Returns:
        Recognized text as string, or None if all attempts failed
    """
    
    for attempt in range(1, max_attempts + 1):
        logger.info(f"Listening attempt {attempt} of {max_attempts}...")
        
        try:
            text = listen(language=language, timeout=timeout)
            if text:
                return text
            
            # If no text was recognized, retry
            if attempt < max_attempts:
                logger.info(f"Retrying... ({max_attempts - attempt} attempts remaining)")
        
        except sr.MicrophoneError:
            # Microphone error is critical, don't retry
            raise
        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {e}")
    
    logger.warning(f"Failed to recognize audio after {max_attempts} attempts.")
    return None


def listen_continuous(callback, language: str = "en-US", timeout: int = 10):
    """
    Continuously listen and process audio input using a callback function.
    
    Runs a loop that captures audio and calls the provided callback function
    with the recognized text. Useful for real-time processing.
    
    Args:
        callback: Function to call with recognized text (signature: callback(text: str))
        language: Language code for recognition (default: "en-US")
        timeout: Maximum listening time per iteration in seconds (default: 10)
    """
    
    try:
        while True:
            text = listen(language=language, timeout=timeout)
            
            if text:
                try:
                    callback(text)
                except Exception as e:
                    logger.error(f"Error in callback: {e}")
            
    except sr.MicrophoneError as e:
        logger.error(f"Microphone error: {e}. Stopping continuous listening.")
    except KeyboardInterrupt:
        logger.info("Continuous listening stopped by user.")
    except Exception as e:
        logger.error(f"Error in continuous listening: {e}")


if __name__ == "__main__":
    """
    Test the listening module directly.
    """
    
    # Configure logging for testing
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("=== MIND Ears Module Test ===\n")
    
    # Test basic listen function
    print("Test 1: Basic listening")
    print("Speak something after the prompt...\n")
    result = listen()
    if result:
        print(f"✓ Recognized: {result}\n")
    else:
        print("✗ Could not recognize speech.\n")
    
    # Test listen with retry
    print("Test 2: Listening with retry (3 attempts)")
    print("Speak something after the prompt...\n")
    result = listen_with_retry(max_attempts=3)
    if result:
        print(f"✓ Recognized: {result}\n")
    else:
        print("✗ Could not recognize speech after 3 attempts.\n")
