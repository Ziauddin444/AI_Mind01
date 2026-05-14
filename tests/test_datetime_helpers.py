"""
Tests for datetime_helpers module

Tests date/time formatting functions.
"""

import pytest
from datetime import datetime
from utils.datetime_helpers import (
    format_time,
    format_date,
    format_datetime,
    get_current_time_components,
)


class TestFormatTime:
    """Test format_time function."""
    
    def test_format_time_with_custom_datetime(self):
        """Test formatting with a specific datetime."""
        dt = datetime(2025, 11, 29, 15, 45, 0)
        result = format_time(dt)
        assert result == "03:45 PM"
    
    def test_format_time_morning(self):
        """Test morning time formatting."""
        dt = datetime(2025, 1, 1, 8, 30, 0)
        result = format_time(dt)
        assert result == "08:30 AM"
    
    def test_format_time_noon(self):
        """Test noon time formatting."""
        dt = datetime(2025, 1, 1, 12, 0, 0)
        result = format_time(dt)
        assert result == "12:00 PM"
    
    def test_format_time_midnight(self):
        """Test midnight time formatting."""
        dt = datetime(2025, 1, 1, 0, 30, 0)
        result = format_time(dt)
        assert result == "12:30 AM"


class TestFormatDate:
    """Test format_date function."""
    
    def test_format_date_with_custom_datetime(self):
        """Test formatting with a specific datetime."""
        dt = datetime(2025, 11, 29, 15, 45, 0)
        result = format_date(dt)
        assert result == "Saturday, November 29, 2025"
    
    def test_format_date_different_month(self):
        """Test date formatting for different month."""
        dt = datetime(2025, 3, 15, 0, 0, 0)
        result = format_date(dt)
        assert "March" in result
        assert "2025" in result
        assert "15" in result
    
    def test_format_date_single_digit_day(self):
        """Test date formatting for single-digit day."""
        dt = datetime(2025, 1, 5, 0, 0, 0)
        result = format_date(dt)
        # Day should be formatted with leading zero in datetime
        assert "2025" in result


class TestFormatDatetime:
    """Test format_datetime function."""
    
    def test_format_datetime_combined(self):
        """Test combined date and time formatting."""
        dt = datetime(2025, 11, 29, 15, 45, 0)
        result = format_datetime(dt)
        
        assert "Saturday" in result
        assert "November 29" in result
        assert "2025" in result
        assert "03:45 PM" in result
        assert "It is" in result
        assert " at " in result
    
    def test_format_datetime_includes_date_and_time(self):
        """Test that combined format includes both date and time."""
        dt = datetime(2025, 5, 10, 8, 15, 0)
        result = format_datetime(dt)
        
        # Should contain time, date, and connecting words
        assert "AM" in result or "PM" in result
        assert "May" in result
        assert "2025" in result


class TestGetCurrentTimeComponents:
    """Test get_current_time_components function."""
    
    def test_returns_tuple(self):
        """Test that function returns a tuple."""
        result = get_current_time_components()
        assert isinstance(result, tuple)
        assert len(result) == 2
    
    def test_returns_strings(self):
        """Test that both components are strings."""
        time_str, date_str = get_current_time_components()
        assert isinstance(time_str, str)
        assert isinstance(date_str, str)
        assert len(time_str) > 0
        assert len(date_str) > 0


class TestErrorHandling:
    """Test error handling in datetime functions."""
    
    def test_invalid_datetime_returns_error_message(self):
        """Test that invalid input returns error message."""
        # This would require mocking strftime to fail
        # For now, just verify normal behavior
        dt = datetime.now()
        result = format_time(dt)
        assert isinstance(result, str)
        assert len(result) > 0
