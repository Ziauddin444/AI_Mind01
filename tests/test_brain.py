"""
Tests for brain module

Tests LLM integration and demo mode.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock
from brain import BrainConfig, initialize_brain, think, _demo_response


class TestBrainConfig:
    """Test BrainConfig initialization."""
    
    def test_config_initialization(self, mock_env):
        """Test that config initializes from environment."""
        config = BrainConfig()
        assert config.api_key == 'test-key-123'
        assert config.model == 'gpt-3.5-turbo'
        assert config.temperature == 0.7
        assert config.max_tokens == 500
    
    def test_config_with_missing_api_key(self, monkeypatch):
        """Test config initialization without API key."""
        monkeypatch.delenv('OPENAI_API_KEY', raising=False)
        config = BrainConfig()
        assert config.api_key is None


class TestInitializeBrain:
    """Test brain initialization."""
    
    def test_initialize_brain_success(self, mock_env):
        """Test successful brain initialization."""
        result = initialize_brain()
        assert result is True
    
    def test_initialize_brain_without_api_key(self, monkeypatch):
        """Test initialization without API key (should still work in demo mode)."""
        monkeypatch.delenv('OPENAI_API_KEY', raising=False)
        result = initialize_brain()
        # Should return True but log warning about demo mode
        assert result is True


class TestDemoResponse:
    """Test demo response function."""
    
    def test_demo_response_time_query(self):
        """Test demo response for time query."""
        result = _demo_response("what's the time")
        assert 'time' in result.lower() or 'PM' in result or 'AM' in result
    
    def test_demo_response_date_query(self):
        """Test demo response for date query."""
        result = _demo_response("what's the date")
        assert 'date' in result.lower() or '2025' in result
    
    def test_demo_response_greeting(self):
        """Test demo response for greeting."""
        result = _demo_response("hello")
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_demo_response_joke(self):
        """Test demo response for joke request."""
        result = _demo_response("tell me a joke")
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_demo_response_unknown_query(self):
        """Test demo response for unknown query."""
        result = _demo_response("some random question")
        assert isinstance(result, str)
        assert len(result) > 0
        # Should mention demo mode or API key
        assert 'demo' in result.lower() or 'API' in result or 'api' in result


class TestThink:
    """Test think function."""
    
    def test_think_with_invalid_prompt(self):
        """Test think with invalid prompt."""
        with pytest.raises(ValueError):
            think('')
        
        with pytest.raises(ValueError):
            think(None)
    
    def test_think_demo_mode_when_no_api_key(self, monkeypatch):
        """Test that demo mode is used when API key is missing."""
        monkeypatch.delenv('OPENAI_API_KEY', raising=False)
        
        result = think("what time is it")
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_think_demo_mode_with_placeholder_key(self, monkeypatch):
        """Test that demo mode is used with placeholder API key."""
        monkeypatch.setenv('OPENAI_API_KEY', 'placeholder-key')
        
        result = think("hello")
        assert isinstance(result, str)
        assert len(result) > 0
    
    @patch('brain.openai.OpenAI')
    def test_think_with_valid_api_key(self, mock_openai_class, mock_env):
        """Test think with valid API key."""
        # Mock the API response
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        mock_client.chat.completions.create.return_value = MagicMock(
            choices=[MagicMock(message=MagicMock(content="Test AI response"))]
        )
        
        result = think("test prompt")
        # Should make API call
        mock_openai_class.assert_called()
    
    @patch('brain.openai.OpenAI')
    def test_think_with_custom_parameters(self, mock_openai_class, mock_env):
        """Test think with custom parameters."""
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        mock_client.chat.completions.create.return_value = MagicMock(
            choices=[MagicMock(message=MagicMock(content="Response"))]
        )
        
        result = think(
            "test",
            temperature=0.5,
            max_tokens=100,
            model="gpt-4"
        )
        
        # Verify API was called with custom parameters
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs['temperature'] == 0.5
        assert call_kwargs['max_tokens'] == 100
        assert call_kwargs['model'] == "gpt-4"


class TestErrorHandling:
    """Test error handling in brain module."""
    
    def test_think_handles_api_errors(self, mock_env):
        """Test that think handles API errors gracefully."""
        with patch('brain.openai.OpenAI') as mock_openai_class:
            mock_client = MagicMock()
            mock_openai_class.return_value = mock_client
            mock_client.chat.completions.create.side_effect = Exception("API Error")
            
            result = think("test")
            # Should still return something (demo response or None)
            assert result is None or isinstance(result, str)
