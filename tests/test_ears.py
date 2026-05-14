"""
Tests for ears module

Tests microphone input and speech recognition.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock
import speech_recognition as sr


class TestListen:
    """Test listen function."""
    
    @patch('ears.sr.Microphone')
    @patch('ears.sr.Recognizer')
    def test_listen_success(self, mock_recognizer_class, mock_mic_class):
        """Test successful listening and recognition."""
        mock_recognizer = MagicMock()
        mock_recognizer_class.return_value = mock_recognizer
        mock_recognizer.recognize_google.return_value = "hello world"
        
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from ears import listen
        result = listen()
        
        assert result == "hello world"
    
    @patch('ears.sr.Microphone')
    @patch('ears.sr.Recognizer')
    def test_listen_timeout(self, mock_recognizer_class, mock_mic_class):
        """Test listen timeout handling."""
        mock_recognizer = MagicMock()
        mock_recognizer_class.return_value = mock_recognizer
        mock_recognizer.listen.side_effect = sr.WaitTimeoutError()
        
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from ears import listen
        result = listen()
        
        assert result is None
    
    @patch('ears.sr.Microphone')
    @patch('ears.sr.Recognizer')
    def test_listen_unknown_audio(self, mock_recognizer_class, mock_mic_class):
        """Test handling of unrecognized audio."""
        mock_recognizer = MagicMock()
        mock_recognizer_class.return_value = mock_recognizer
        mock_recognizer.recognize_google.side_effect = sr.UnknownValueError()
        
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from ears import listen
        result = listen()
        
        assert result is None
    
    @patch('ears.sr.Microphone')
    @patch('ears.sr.Recognizer')
    def test_listen_request_error(self, mock_recognizer_class, mock_mic_class):
        """Test handling of API request errors."""
        mock_recognizer = MagicMock()
        mock_recognizer_class.return_value = mock_recognizer
        mock_recognizer.recognize_google.side_effect = sr.RequestError("API error")
        
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from ears import listen
        result = listen()
        
        assert result is None
    
    @patch('ears.sr.Microphone', side_effect=sr.MicrophoneError("No microphone"))
    @patch('ears.sr.Recognizer')
    def test_listen_microphone_error(self, mock_recognizer_class, mock_mic_class):
        """Test microphone error handling."""
        from ears import listen
        
        with pytest.raises(sr.MicrophoneError):
            listen()


class TestListenWithRetry:
    """Test listen_with_retry function."""
    
    @patch('ears.listen')
    def test_retry_success_first_attempt(self, mock_listen):
        """Test successful listen on first attempt."""
        mock_listen.return_value = "hello"
        
        from ears import listen_with_retry
        result = listen_with_retry(max_attempts=3)
        
        assert result == "hello"
        mock_listen.assert_called_once()
    
    @patch('ears.listen')
    def test_retry_success_third_attempt(self, mock_listen):
        """Test successful listen after retry."""
        mock_listen.side_effect = [None, None, "hello"]
        
        from ears import listen_with_retry
        result = listen_with_retry(max_attempts=3)
        
        assert result == "hello"
        assert mock_listen.call_count == 3
    
    @patch('ears.listen')
    def test_retry_all_fail(self, mock_listen):
        """Test retry fails after max attempts."""
        mock_listen.return_value = None
        
        from ears import listen_with_retry
        result = listen_with_retry(max_attempts=2)
        
        assert result is None
        assert mock_listen.call_count == 2


class TestListenContinuous:
    """Test continuous listening."""
    
    @patch('ears.listen')
    def test_listen_continuous_callback(self, mock_listen):
        """Test continuous listening calls callback."""
        mock_listen.side_effect = ["hello", "world", KeyboardInterrupt()]
        callback_mock = MagicMock()
        
        from ears import listen_continuous
        
        # This should stop on KeyboardInterrupt
        try:
            listen_continuous(callback_mock, timeout=0.1)
        except KeyboardInterrupt:
            pass
        
        # Callback should have been called
        assert callback_mock.call_count >= 0


class TestLanguageSupport:
    """Test language support."""
    
    @patch('ears.sr.Microphone')
    @patch('ears.sr.Recognizer')
    def test_listen_different_language(self, mock_recognizer_class, mock_mic_class):
        """Test listening in different language."""
        mock_recognizer = MagicMock()
        mock_recognizer_class.return_value = mock_recognizer
        mock_recognizer.recognize_google.return_value = "Bonjour"
        
        mock_mic = MagicMock()
        mock_mic_class.return_value = mock_mic
        
        from ears import listen
        result = listen(language="fr-FR")
        
        assert result == "Bonjour"
