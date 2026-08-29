"""
Test Configuration and Fixtures

Provides shared test utilities and mock objects for the test suite.
"""

import pytest
import sys
from unittest.mock import Mock, MagicMock, patch
from datetime import datetime


# Add project root to path for imports
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@pytest.fixture
def mock_logger():
    """Mock logger for testing."""
    return Mock()


@pytest.fixture
def mock_datetime():
    """Fixed datetime for consistent testing."""
    return datetime(2025, 11, 29, 15, 45, 0)  # 3:45 PM, Nov 29, 2025


@pytest.fixture
def mock_openai_client():
    """Mock OpenAI client."""
    client = MagicMock()
    client.chat.completions.create.return_value = MagicMock(
        choices=[MagicMock(message=MagicMock(content="Test response"))]
    )
    return client


@pytest.fixture
def mock_recognizer():
    """Mock speech recognizer."""
    recognizer = MagicMock()
    recognizer.recognize_google.return_value = "test audio input"
    return recognizer


@pytest.fixture
def mock_engine():
    """Mock pyttsx3 engine."""
    engine = MagicMock()
    engine.say.return_value = None
    engine.runAndWait.return_value = None
    engine.getProperty.return_value = [MagicMock(name="Test Voice", id="0")]
    return engine


@pytest.fixture
def mock_env(monkeypatch):
    """Mock environment variables."""
    monkeypatch.setenv('OPENAI_API_KEY', 'test-key-123')
    monkeypatch.setenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    monkeypatch.setenv('OPENAI_TEMPERATURE', '0.7')
    monkeypatch.setenv('OPENAI_MAX_TOKENS', '500')


@pytest.fixture
def brain_config(mock_env):
    """BrainConfig instance with test values."""
    from brain import BrainConfig
    return BrainConfig()


@pytest.fixture
def skill_registry():
    """Fresh skill registry for testing."""
    from core import SkillRegistry, reset_registry
    reset_registry()
    registry = SkillRegistry()
    return registry


@pytest.fixture
def di_container():
    """Fresh DI container for testing."""
    from core import DIContainer, reset_container
    reset_container()
    container = DIContainer()
    return container


@pytest.fixture(autouse=True)
def cleanup_modules():
    """Clean up modules after each test."""
    yield
    # Clear any global state
    from core import reset_registry, reset_container
    reset_registry()
    reset_container()
