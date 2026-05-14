"""
Tests for skills module

Tests skill execution and system interaction functions.
"""

import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime


class TestTimeSkills:
    """Test time-related skills."""
    
    @patch('skills.datetime')
    def test_tell_time(self, mock_datetime):
        """Test telling the time."""
        mock_datetime.now.return_value = datetime(2025, 11, 29, 15, 45, 0)
        from skills import tell_time
        
        result = tell_time()
        assert "3:45 PM" in result or "15:45" in result or "3" in result
    
    @patch('skills.datetime')
    def test_tell_date(self, mock_datetime):
        """Test telling the date."""
        mock_datetime.now.return_value = datetime(2025, 11, 29, 15, 45, 0)
        from skills import tell_date
        
        result = tell_date()
        assert "2025" in result or "November" in result or "29" in result
    
    @patch('skills.datetime')
    def test_tell_datetime(self, mock_datetime):
        """Test telling date and time."""
        mock_datetime.now.return_value = datetime(2025, 11, 29, 15, 45, 0)
        from skills import tell_datetime
        
        result = tell_datetime()
        assert isinstance(result, str)
        assert len(result) > 0
        assert "It is" in result or "2025" in result


class TestWebSkills:
    """Test web-related skills."""
    
    @patch('skills.webbrowser.open')
    def test_open_google(self, mock_browser):
        """Test opening Google."""
        from skills import open_google
        
        result = open_google('python')
        assert result is True
        mock_browser.assert_called_once()
    
    @patch('skills.webbrowser.open')
    def test_open_website(self, mock_browser):
        """Test opening website."""
        from skills import open_website
        
        result = open_website('github.com')
        assert result is True
        mock_browser.assert_called_once()
    
    def test_open_website_invalid_url(self):
        """Test open_website with invalid URL."""
        from skills import open_website
        
        result = open_website('')
        assert result is False
        
        result = open_website(None)
        assert result is False


class TestSystemSkills:
    """Test system-related skills."""
    
    @patch('skills.psutil.virtual_memory')
    @patch('skills.psutil.cpu_percent')
    @patch('skills.psutil.disk_usage')
    def test_get_system_info(self, mock_disk, mock_cpu, mock_memory):
        """Test getting system information."""
        # Mock system info
        mock_memory.return_value = MagicMock(percent=50)
        mock_cpu.return_value = 25
        mock_disk.return_value = MagicMock(percent=75)
        
        from skills import get_system_info
        
        result = get_system_info()
        assert isinstance(result, dict)
        assert 'memory' in result or 'cpu' in result or 'disk' in result
    
    @patch('skills.pyautogui.screenshot')
    def test_take_screenshot(self, mock_screenshot):
        """Test taking a screenshot."""
        from skills import take_screenshot
        
        mock_screenshot.return_value = MagicMock()
        result = take_screenshot()
        # Result should be a path or True
        assert result is not None


class TestErrorHandling:
    """Test error handling in skills."""
    
    def test_invalid_inputs_handled_gracefully(self):
        """Test that invalid inputs are handled gracefully."""
        from skills import open_website, open_google
        
        # These should not raise exceptions
        assert open_website('') is False
        assert open_website(None) is False
        assert open_google(None) is not None  # Returns False or some value
