"""
Tests for voice module

Tests text-to-speech output and engine management.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock
import pyttsx3


class TestVoiceEngine:
    """Test VoiceEngine singleton pattern."""
    
    def test_engine_initialization(self):
        """Test engine initializes on first access."""
        from voice import VoiceEngine
        
        engine1 = VoiceEngine.get_engine()
        engine2 = VoiceEngine.get_engine()
        
        # Should return same instance (singleton)
        assert engine1 is engine2
    
    @patch('voice.pyttsx3.init')
    def test_engine_configuration(self, mock_init):
        """Test engine is properly configured."""
        mock_engine = MagicMock()
        mock_init.return_value = mock_engine
        
        from voice import VoiceEngine
        VoiceEngine._engine = None  # Reset singleton
        
        engine = VoiceEngine.get_engine()
        
        # Verify configuration calls
        mock_engine.setProperty.assert_called()


class TestSpeak:
    """Test speak function."""
    
    @patch('voice.VoiceEngine.get_engine')
    def test_speak_valid_text(self, mock_get_engine):
        """Test speaking valid text."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import speak
        result = speak("Hello world")
        
        assert result is True
        mock_engine.say.assert_called_once_with("Hello world")
        mock_engine.runAndWait.assert_called_once()
    
    @patch('voice.VoiceEngine.get_engine')
    def test_speak_invalid_text(self, mock_get_engine):
        """Test speaking with invalid text."""
        from voice import speak
        
        assert speak('') is False
        assert speak(None) is False
        assert speak(123) is False
    
    @patch('voice.VoiceEngine.get_engine')
    def test_speak_async_nonblocking(self, mock_get_engine):
        """Test async speaking (non-blocking)."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import speak_async
        result = speak_async("Async test")
        
        assert result is True
        mock_engine.say.assert_called_once()
    
    @patch('voice.VoiceEngine.get_engine', side_effect=Exception("Engine error"))
    def test_speak_handles_engine_error(self, mock_get_engine):
        """Test error handling when engine fails."""
        from voice import speak
        
        result = speak("Test")
        assert result is False
    
    @patch('voice.VoiceEngine.get_engine')
    def test_speak_long_text(self, mock_get_engine):
        """Test speaking long text."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import speak
        long_text = "This is a very long piece of text. " * 50
        result = speak(long_text)
        
        assert result is True
        mock_engine.say.assert_called_once()


class TestVolumeControl:
    """Test volume and rate control."""
    
    @patch('voice.VoiceEngine.get_engine')
    def test_set_rate_valid(self, mock_get_engine):
        """Test setting speech rate."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import set_rate
        set_rate(100)
        
        mock_engine.setProperty.assert_called_with('rate', 100)
    
    @patch('voice.VoiceEngine.get_engine')
    def test_set_rate_invalid(self, mock_get_engine):
        """Test setting invalid speech rate."""
        from voice import set_rate
        
        # These should not crash
        set_rate(-1)
        set_rate(1000)
        set_rate("invalid")
    
    @patch('voice.VoiceEngine.get_engine')
    def test_set_volume_valid(self, mock_get_engine):
        """Test setting volume."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import set_volume
        set_volume(0.5)
        
        mock_engine.setProperty.assert_called_with('volume', 0.5)
    
    @patch('voice.VoiceEngine.get_engine')
    def test_set_volume_invalid(self, mock_get_engine):
        """Test invalid volume values."""
        from voice import set_volume
        
        # These should not crash, just be ignored
        set_volume(-0.5)  # Too low
        set_volume(1.5)   # Too high
        set_volume("loud") # Invalid type


class TestVoiceSelection:
    """Test voice selection."""
    
    @patch('voice.VoiceEngine.get_engine')
    def test_list_voices(self, mock_get_engine):
        """Test listing available voices."""
        mock_engine = MagicMock()
        mock_voice = MagicMock()
        mock_voice.id = "test-voice-1"
        mock_voice.name = "Test Voice"
        mock_engine.getProperty.return_value = [mock_voice]
        mock_get_engine.return_value = mock_engine
        
        from voice import list_voices
        voices = list_voices()
        
        assert isinstance(voices, list)
        assert len(voices) > 0
    
    @patch('voice.VoiceEngine.get_engine')
    def test_set_voice(self, mock_get_engine):
        """Test setting voice."""
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        
        from voice import set_voice
        set_voice("voice-id-123")
        
        mock_engine.setProperty.assert_called()
