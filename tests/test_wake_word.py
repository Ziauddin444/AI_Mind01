"""
Tests for wake_word module

Tests wake word detection functionality.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock, call
import threading


class TestWakeWordDetector:
    """Test WakeWordDetector class."""
    
    def test_detector_initialization(self):
        """Test wake word detector initializes."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        assert detector.recognizer is not None
        assert detector.is_listening is False
        assert len(detector.WAKE_WORDS) > 0
    
    def test_detect_wake_word_exact_match(self):
        """Test exact wake word detection."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        # Test exact matches
        assert detector.detect_wake_word("hey mind") is True
        assert detector.detect_wake_word("Hey MIND") is True
        assert detector.detect_wake_word("HEY MIND") is True
    
    def test_detect_wake_word_in_sentence(self):
        """Test wake word detection in longer text."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        assert detector.detect_wake_word("hey mind what time is it") is True
        assert detector.detect_wake_word("hello mind open google") is True
        assert detector.detect_wake_word("ok mind play music") is True
    
    def test_detect_wake_word_no_match(self):
        """Test no false positives."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        assert detector.detect_wake_word("hello there") is False
        assert detector.detect_wake_word("what time is it") is False
        assert detector.detect_wake_word("") is False
        assert detector.detect_wake_word(None) is False
    
    def test_detector_with_callback(self):
        """Test detector calls callback on wake word."""
        from wake_word import WakeWordDetector
        
        callback_mock = MagicMock()
        detector = WakeWordDetector(on_wake_word=callback_mock)
        
        assert detector.on_wake_word is callback_mock


class TestListenForWakeWord:
    """Test listen_for_wake_word method."""
    
    @patch('wake_word.sr.Microphone')
    def test_listen_for_wake_word_detected(self, mock_mic_class):
        """Test wake word detection in listening."""
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from wake_word import WakeWordDetector
        detector = WakeWordDetector()
        
        # Mock recognizer
        with patch.object(detector.recognizer, 'listen', return_value=MagicMock()):
            with patch.object(detector.recognizer, 'recognize_google', return_value="hey mind"):
                result = detector.listen_for_wake_word()
                
                assert result == "hey mind"
    
    @patch('wake_word.sr.Microphone')
    def test_listen_for_wake_word_not_detected(self, mock_mic_class):
        """Test when non-wake-word is heard."""
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from wake_word import WakeWordDetector
        detector = WakeWordDetector()
        
        with patch.object(detector.recognizer, 'listen', return_value=MagicMock()):
            with patch.object(detector.recognizer, 'recognize_google', return_value="hello there"):
                result = detector.listen_for_wake_word()
                
                assert result is None
    
    @patch('wake_word.sr.Microphone')
    def test_listen_for_wake_word_timeout(self, mock_mic_class):
        """Test timeout handling."""
        import speech_recognition as sr
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from wake_word import WakeWordDetector
        detector = WakeWordDetector()
        
        with patch.object(detector.recognizer, 'listen', side_effect=sr.WaitTimeoutError()):
            result = detector.listen_for_wake_word()
            
            assert result is None
    
    @patch('wake_word.sr.Microphone')
    def test_listen_for_wake_word_unrecognized(self, mock_mic_class):
        """Test unrecognized audio handling."""
        import speech_recognition as sr
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from wake_word import WakeWordDetector
        detector = WakeWordDetector()
        
        with patch.object(detector.recognizer, 'listen', return_value=MagicMock()):
            with patch.object(detector.recognizer, 'recognize_google', side_effect=sr.UnknownValueError()):
                result = detector.listen_for_wake_word()
                
                assert result is None


class TestListenContinuously:
    """Test continuous listening for wake word."""
    
    @patch('wake_word.WakeWordDetector.listen_for_wake_word')
    def test_listen_continuously_detects(self, mock_listen):
        """Test continuous listening detects wake word."""
        from wake_word import WakeWordDetector
        import threading
        
        # Return "hey mind" on first call, set stop event on second
        mock_listen.side_effect = ["hey mind", None]
        
        callback_mock = MagicMock()
        detector = WakeWordDetector(on_wake_word=callback_mock)
        
        stop_event = threading.Event()
        result = detector.listen_continuously(stop_event)
        
        assert result is True
        callback_mock.assert_called_once()
    
    @patch('wake_word.WakeWordDetector.listen_for_wake_word')
    def test_listen_continuously_respects_stop_event(self, mock_listen):
        """Test that stop event stops listening."""
        from wake_word import WakeWordDetector
        import threading
        
        mock_listen.return_value = None
        detector = WakeWordDetector()
        
        stop_event = threading.Event()
        stop_event.set()  # Set immediately
        
        result = detector.listen_continuously(stop_event)
        
        assert result is False


class TestSensitivityThreshold:
    """Test sensitivity threshold."""
    
    def test_detector_sensitivity_setting(self):
        """Test detector sensitivity can be set."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector(sensitivity=0.9)
        
        assert detector.sensitivity == 0.9
    
    def test_detector_energy_threshold(self):
        """Test energy threshold is set."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        
        # Check that energy threshold is set
        assert detector.recognizer.energy_threshold > 0


class TestStopMethod:
    """Test stop method."""
    
    def test_stop_listening(self):
        """Test stop method sets listening flag."""
        from wake_word import WakeWordDetector
        
        detector = WakeWordDetector()
        detector.is_listening = True
        detector.stop()
        
        assert detector.is_listening is False
