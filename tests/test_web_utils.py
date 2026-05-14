"""
Tests for web_utils module

Tests URL opening and web service functions.
"""

import pytest
from unittest.mock import patch, MagicMock
from utils.web_utils import (
    open_url_service,
    open_url_direct,
    open_google,
    open_youtube,
    open_github,
    open_stackoverflow,
    open_website,
    WEB_SERVICES,
)


class TestOpenUrlService:
    """Test open_url_service function."""
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_google_search(self, mock_webbrowser):
        """Test opening Google search."""
        result = open_url_service('google', 'python tutorials')
        
        assert result is True
        mock_webbrowser.assert_called_once()
        call_args = mock_webbrowser.call_args[0][0]
        assert 'google.com/search' in call_args
        assert 'python+tutorials' in call_args
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_google_homepage(self, mock_webbrowser):
        """Test opening Google homepage (no query)."""
        result = open_url_service('google')
        
        assert result is True
        mock_webbrowser.assert_called_once()
        call_args = mock_webbrowser.call_args[0][0]
        assert call_args == 'https://www.google.com'
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_youtube_search(self, mock_webbrowser):
        """Test opening YouTube search."""
        result = open_url_service('youtube', 'machine learning')
        
        assert result is True
        call_args = mock_webbrowser.call_args[0][0]
        assert 'youtube.com' in call_args
        assert 'machine+learning' in call_args
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_github_profile(self, mock_webbrowser):
        """Test opening GitHub user profile."""
        result = open_url_service('github', 'ziauddin')
        
        assert result is True
        call_args = mock_webbrowser.call_args[0][0]
        assert 'github.com/ziauddin' in call_args
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_stackoverflow_homepage(self, mock_webbrowser):
        """Test opening Stack Overflow."""
        result = open_url_service('stackoverflow')
        
        assert result is True
        call_args = mock_webbrowser.call_args[0][0]
        assert 'stackoverflow' in call_args
    
    def test_invalid_service_returns_false(self):
        """Test that invalid service returns False."""
        result = open_url_service('invalid_service', 'query')
        assert result is False
    
    @patch('utils.web_utils.webbrowser.open', side_effect=Exception("Browser error"))
    def test_exception_handling(self, mock_webbrowser):
        """Test exception handling."""
        result = open_url_service('google', 'test')
        assert result is False


class TestOpenUrlDirect:
    """Test open_url_direct function."""
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_url_with_https(self, mock_webbrowser):
        """Test opening URL with https."""
        result = open_url_direct('https://github.com')
        
        assert result is True
        mock_webbrowser.assert_called_once_with('https://github.com')
    
    @patch('utils.web_utils.webbrowser.open')
    def test_open_url_without_protocol(self, mock_webbrowser):
        """Test opening URL without http/https prefix."""
        result = open_url_direct('example.com')
        
        assert result is True
        mock_webbrowser.assert_called_once_with('https://example.com')
    
    def test_invalid_url_returns_false(self):
        """Test that invalid URL returns False."""
        assert open_url_direct('') is False
        assert open_url_direct(None) is False
    
    @patch('utils.web_utils.webbrowser.open', side_effect=Exception("Error"))
    def test_exception_handling(self, mock_webbrowser):
        """Test exception handling."""
        result = open_url_direct('https://example.com')
        assert result is False


class TestConvenienceWrappers:
    """Test convenience wrapper functions."""
    
    @patch('utils.web_utils.open_url_service')
    def test_open_google_wrapper(self, mock_service):
        """Test open_google wrapper."""
        mock_service.return_value = True
        open_google('python')
        mock_service.assert_called_once_with('google', 'python')
    
    @patch('utils.web_utils.open_url_service')
    def test_open_youtube_wrapper(self, mock_service):
        """Test open_youtube wrapper."""
        mock_service.return_value = True
        open_youtube('tutorial')
        mock_service.assert_called_once_with('youtube', 'tutorial')
    
    @patch('utils.web_utils.open_url_service')
    def test_open_github_wrapper(self, mock_service):
        """Test open_github wrapper."""
        mock_service.return_value = True
        open_github('torvalds')
        mock_service.assert_called_once_with('github', 'torvalds')
    
    @patch('utils.web_utils.open_url_service')
    def test_open_stackoverflow_wrapper(self, mock_service):
        """Test open_stackoverflow wrapper."""
        mock_service.return_value = True
        open_stackoverflow()
        mock_service.assert_called_once_with('stackoverflow')
    
    @patch('utils.web_utils.open_url_direct')
    def test_open_website_wrapper(self, mock_direct):
        """Test open_website wrapper."""
        mock_direct.return_value = True
        open_website('https://example.com')
        mock_direct.assert_called_once_with('https://example.com')
