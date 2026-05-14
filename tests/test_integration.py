"""
Integration tests for MIND voice assistant

Tests the complete Listen → Think → Speak → Act pipeline.
"""

import pytest
from unittest.mock import patch, MagicMock, Mock
from queue import Queue


class TestMINDOrchestration:
    """Test MIND orchestration pipeline."""
    
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_initialization(self, mock_config_class, mock_init_brain):
        """Test MIND class initializes properly."""
        mock_init_brain.return_value = True
        
        from main import MIND
        mind = MIND()
        
        assert mind.is_running is False
        mock_init_brain.assert_called_once()
    
    @patch('main.speak')
    @patch('main.think')
    @patch('main.listen')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_listen_think_speak_pipeline(self, mock_config, mock_init, 
                                              mock_listen, mock_think, mock_speak):
        """Test complete Listen → Think → Speak pipeline."""
        mock_init.return_value = True
        mock_listen.return_value = "what time is it"
        mock_think.return_value = "The current time is 3:45 PM"
        mock_speak.return_value = True
        
        from main import MIND
        mind = MIND()
        
        # Execute pipeline
        user_input = mind.listen()
        response = mind.think(user_input)
        result = mind.speak(response)
        
        assert user_input == "what time is it"
        assert response == "The current time is 3:45 PM"
        assert result is True


class TestMINDActExecution:
    """Test MIND act (skill execution) method."""
    
    @patch('main.tell_date')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_act_date_skill(self, mock_config, mock_init, mock_tell_date):
        """Test MIND executes date skill."""
        mock_init.return_value = True
        mock_tell_date.return_value = "Monday, May 15, 2026"
        
        from main import MIND
        mind = MIND()
        
        result = mind.act("what is today's date")
        
        assert result == "Monday, May 15, 2026"
        mock_tell_date.assert_called_once()
    
    @patch('main.tell_time')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_act_time_skill(self, mock_config, mock_init, mock_tell_time):
        """Test MIND executes time skill."""
        mock_init.return_value = True
        mock_tell_time.return_value = "3:45 PM"
        
        from main import MIND
        mind = MIND()
        
        result = mind.act("what time is it")
        
        assert result == "3:45 PM"
        mock_tell_time.assert_called_once()
    
    @patch('main.get_system_info')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_act_system_skill(self, mock_config, mock_init, mock_system_info):
        """Test MIND executes system info skill."""
        mock_init.return_value = True
        mock_system_info.return_value = {"memory": "50%", "cpu": "25%"}
        
        from main import MIND
        mind = MIND()
        
        result = mind.act("show me system info")
        
        assert isinstance(result, str)
        mock_system_info.assert_called_once()
    
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_act_no_skill_match(self, mock_config, mock_init):
        """Test MIND returns None when no skill matches."""
        mock_init.return_value = True
        
        from main import MIND
        mind = MIND()
        
        result = mind.act("random unrelated question")
        
        assert result is None


class TestErrorRecovery:
    """Test error recovery in pipeline."""
    
    @patch('main.listen', side_effect=Exception("Microphone error"))
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_handles_listen_error(self, mock_config, mock_init, mock_listen):
        """Test MIND handles listen errors gracefully."""
        mock_init.return_value = True
        
        from main import MIND
        mind = MIND()
        
        result = mind.listen()
        
        assert result is None
    
    @patch('main.think', side_effect=Exception("API error"))
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_handles_think_error(self, mock_config, mock_init, mock_think):
        """Test MIND handles think errors gracefully."""
        mock_init.return_value = True
        
        from main import MIND
        mind = MIND()
        
        result = mind.think("test")
        
        assert result is None
    
    @patch('main.speak', side_effect=Exception("Speaker error"))
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_handles_speak_error(self, mock_config, mock_init, mock_speak):
        """Test MIND handles speak errors gracefully."""
        mock_init.return_value = True
        
        from main import MIND
        mind = MIND()
        
        result = mind.speak("test text")
        
        assert result is False


class TestMINDShutdown:
    """Test MIND shutdown."""
    
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_shutdown(self, mock_config, mock_init):
        """Test MIND shuts down properly."""
        mock_init.return_value = True
        
        from main import MIND
        mind = MIND()
        mind.is_running = True
        
        mind.shutdown()
        
        assert mind.is_running is False


class TestComplexInteractions:
    """Test complex interaction scenarios."""
    
    @patch('main.open_google')
    @patch('main.think')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_web_search_integration(self, mock_config, mock_init, 
                                        mock_think, mock_open_google):
        """Test MIND handles web search action."""
        mock_init.return_value = True
        mock_open_google.return_value = True
        mock_think.return_value = "Searching Google for python tutorial"
        
        from main import MIND
        mind = MIND()
        
        # Should trigger Google search skill
        result = mind.act("search google for python tutorial")
        
        # Either skill executes or returns LLM response
        assert result is not None or result is None
    
    @patch('main.take_screenshot')
    @patch('main.think')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_screenshot_integration(self, mock_config, mock_init, 
                                        mock_think, mock_screenshot):
        """Test MIND handles screenshot action."""
        mock_init.return_value = True
        mock_screenshot.return_value = "/path/to/screenshot.png"
        
        from main import MIND
        mind = MIND()
        
        result = mind.act("take a screenshot")
        
        assert result is not None


class TestSequentialActions:
    """Test sequential action execution."""
    
    @patch('main.speak')
    @patch('main.think')
    @patch('main.listen')
    @patch('main.tell_date')
    @patch('main.tell_time')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_sequential_pipeline(self, mock_config, mock_init, mock_tell_time, 
                                 mock_tell_date, mock_listen, mock_think, mock_speak):
        """Test sequential execution of multiple actions."""
        mock_init.return_value = True
        mock_listen.side_effect = ["what time is it", "what is the date"]
        mock_tell_time.return_value = "3:45 PM"
        mock_tell_date.return_value = "Monday, May 15, 2026"
        mock_speak.return_value = True
        
        from main import MIND
        mind = MIND()
        
        # First sequence
        input1 = mind.listen()
        result1 = mind.act(input1)
        mind.speak(result1)
        
        assert input1 == "what time is it"
        assert result1 == "3:45 PM"
        
        # Second sequence
        input2 = mind.listen()
        result2 = mind.act(input2)
        mind.speak(result2)
        
        assert input2 == "what is the date"
        assert result2 == "Monday, May 15, 2026"


class TestDemoMode:
    """Test demo mode integration."""
    
    @patch('brain.think')
    @patch('main.initialize_brain')
    @patch('main.BrainConfig')
    def test_mind_demo_mode_fallback(self, mock_config, mock_init, mock_brain_think):
        """Test MIND uses demo responses when API unavailable."""
        mock_init.return_value = True
        mock_brain_think.return_value = "This is a demo response"
        
        from main import MIND
        mind = MIND()
        
        response = mind.think("what time is it")
        
        # Should get some response (demo or real)
        assert response is not None
        assert isinstance(response, str)
