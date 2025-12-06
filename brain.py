"""
Brain Module - LLM Integration with OpenAI

Handles communication with OpenAI's API to generate intelligent responses
using GPT models. Securely loads API key from environment variables.
"""

import os
import logging
from typing import Optional, List, Dict
from dotenv import load_dotenv
import openai


logger = logging.getLogger(__name__)

# Load environment variables from .env file
load_dotenv()


class BrainConfig:
    """Configuration for the Brain (LLM) module."""
    
    def __init__(self):
        """Initialize brain configuration from environment variables."""
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        self.temperature = float(os.getenv('OPENAI_TEMPERATURE', '0.7'))
        self.max_tokens = int(os.getenv('OPENAI_MAX_TOKENS', '500'))
        self.system_prompt = os.getenv(
            'OPENAI_SYSTEM_PROMPT',
            'You are MIND, a helpful, intelligent voice assistant. '
            'Provide concise, clear responses suitable for voice output. '
            'Keep responses brief and natural-sounding.'
        )
        
        self._validate()
    
    def _validate(self) -> None:
        """Validate configuration."""
        if not self.api_key:
            logger.warning(
                "OPENAI_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )


def initialize_brain() -> bool:
    """
    Initialize the OpenAI API with the API key from environment.
    
    Returns:
        True if successfully initialized, False otherwise
    """
    config = BrainConfig()
    
    if not config.api_key:
        logger.error(
            "Cannot initialize brain: OpenAI API key is missing. "
            "Set OPENAI_API_KEY in your .env file."
        )
        return False
    
    try:
        # OpenAI v2.x uses client initialization instead of api_key assignment
        # Just validate the key can be used
        client = openai.OpenAI(api_key=config.api_key)
        logger.info(f"Brain initialized with model: {config.model}")
        return True
    
    except Exception as e:
        logger.error(f"Error initializing OpenAI API: {e}")
        return False


def _demo_response(prompt: str) -> str:
    """
    Generate a demo response without using OpenAI API.
    
    This is useful for testing without an API key or when API is unavailable.
    Provides intelligent mock responses based on the input.
    
    Args:
        prompt: User's question or command
        
    Returns:
        A demo response string
    """
    prompt_lower = prompt.lower()
    
    # Time and date queries
    if any(word in prompt_lower for word in ["time", "what's the time", "what is the time"]):
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
    
    if any(word in prompt_lower for word in ["date", "what's the date", "what is the date"]):
        from datetime import datetime
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today's date is {current_date}."
    
    # Math queries
    if "2+2" in prompt_lower or "two plus two" in prompt_lower:
        return "2 + 2 equals 4."
    
    if "what" in prompt_lower and ("mean" in prompt_lower or "definition" in prompt_lower):
        keyword = prompt.replace("what", "").replace("mean", "").replace("is", "").replace("the", "").replace("definition", "").replace("of", "").strip()
        if keyword:
            return f"I'd need access to the internet to look up the exact definition of '{keyword}', but I can provide a general explanation if you'd like. You have a valid OpenAI API key for more detailed responses."
    
    # Greeting responses
    if any(word in prompt_lower for word in ["hello", "hi", "hey", "greetings"]):
        return "Hello! I'm MIND, your AI voice assistant. How can I help you today?"
    
    if any(word in prompt_lower for word in ["how are you", "how's it going"]):
        return "I'm functioning perfectly! Thanks for asking. How can I assist you?"
    
    # Joke/fun queries
    if "joke" in prompt_lower:
        return "Why did the AI go to school? To improve its neural network! 😄"
    
    # Help queries
    if any(word in prompt_lower for word in ["help", "what can you do", "capabilities"]):
        return "I can help you with: telling the time and date, answering questions, controlling system functions like volume, taking screenshots, and more. For advanced features, please add a valid OpenAI API key to your .env file."
    
    # Default response
    return f"That's an interesting question: '{prompt[:50]}...'. I'm in demo mode without a live API connection. To get full AI responses, please add a valid OpenAI API key to your .env file. You can get one from: https://platform.openai.com/api-keys"


def think(
    prompt: str,
    system_prompt: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    model: Optional[str] = None
) -> Optional[str]:
    """
    Send a prompt to the LLM and get a response.
    
    Args:
        prompt: User's text input/question
        system_prompt: Optional custom system prompt (overrides default)
        temperature: Optional creativity level (0.0-2.0, default: 0.7)
        max_tokens: Optional max response length (default: 500)
        model: Optional model name (default: gpt-3.5-turbo)
    
    Returns:
        AI-generated response as string, or None if request fails
        
    Raises:
        ValueError: If prompt is empty or API key is not set
    """
    
    if not prompt or not isinstance(prompt, str):
        logger.error("Invalid prompt: must be a non-empty string")
        raise ValueError("Prompt must be a non-empty string")
    
    config = BrainConfig()
    
    if not config.api_key or "placeholder" in config.api_key.lower():
        logger.warning("⚠️  OpenAI API key is not configured or is a placeholder")
        logger.info("Entering DEMO MODE - Using local responses")
        return _demo_response(prompt)
    
    # Use provided parameters or fall back to config defaults
    use_system_prompt = system_prompt or config.system_prompt
    use_temperature = temperature if temperature is not None else config.temperature
    use_max_tokens = max_tokens or config.max_tokens
    use_model = model or config.model
    
    try:
        logger.info(f"Sending prompt to {use_model}: {prompt[:100]}...")
        
        # Use modern OpenAI API (v2.x)
        client = openai.OpenAI(api_key=config.api_key)
        
        response = client.chat.completions.create(
            model=use_model,
            messages=[
                {
                    "role": "system",
                    "content": use_system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=use_temperature,
            max_tokens=use_max_tokens
        )
        
        # Extract the response text
        assistant_message = response.choices[0].message.content.strip()
        
        logger.info(f"Received response: {assistant_message[:100]}...")
        
        return assistant_message
    
    except openai.AuthenticationError:
        logger.error("❌ Authentication failed: Invalid API key")
        logger.error("   Please set a valid OPENAI_API_KEY in your .env file")
        logger.error("   Get one from: https://platform.openai.com/api-keys")
        logger.info("Falling back to DEMO MODE...")
        return _demo_response(prompt)
    
    except openai.RateLimitError:
        logger.error("Rate limit exceeded: Too many requests to OpenAI API")
        logger.info("Falling back to DEMO MODE...")
        return _demo_response(prompt)
    
    except openai.APIError as e:
        logger.error(f"OpenAI API error: {e}")
        logger.info("Falling back to DEMO MODE...")
        return _demo_response(prompt)
    
    except Exception as e:
        logger.error(f"Unexpected error during API call: {e}")
        logger.info("Falling back to DEMO MODE...")
        return _demo_response(prompt)


def think_with_context(
    prompt: str,
    conversation_history: List[Dict[str, str]] = None,
    system_prompt: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    model: Optional[str] = None
) -> Optional[str]:
    """
    Send a prompt to the LLM with conversation history context.
    
    Maintains context from previous messages for more coherent conversations.
    
    Args:
        prompt: Current user input
        conversation_history: List of previous messages [{"role": "user"/"assistant", "content": "..."}]
        system_prompt: Optional custom system prompt
        temperature: Optional creativity level
        max_tokens: Optional max response length
        model: Optional model name
    
    Returns:
        AI-generated response as string, or None if request fails
    """
    
    if not prompt or not isinstance(prompt, str):
        logger.error("Invalid prompt: must be a non-empty string")
        raise ValueError("Prompt must be a non-empty string")
    
    config = BrainConfig()
    
    if not config.api_key:
        logger.error("OpenAI API key not configured")
        raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY in .env")
    
    use_system_prompt = system_prompt or config.system_prompt
    use_temperature = temperature if temperature is not None else config.temperature
    use_max_tokens = max_tokens or config.max_tokens
    use_model = model or config.model
    
    try:
        # Build message list with history and current prompt
        messages = [{"role": "system", "content": use_system_prompt}]
        
        # Add conversation history if provided
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current prompt
        messages.append({"role": "user", "content": prompt})
        
        logger.info(f"Sending prompt with context to {use_model}: {prompt[:100]}...")
        
        client = openai.OpenAI(api_key=config.api_key)
        
        response = client.chat.completions.create(
            model=use_model,
            messages=messages,
            temperature=use_temperature,
            max_tokens=use_max_tokens
        )
        
        assistant_message = response.choices[0].message.content.strip()
        logger.info(f"Received response: {assistant_message[:100]}...")
        
        return assistant_message
    
    except openai.AuthenticationError:
        logger.error("Authentication failed: Invalid API key")
        return None
    
    except openai.RateLimitError:
        logger.error("Rate limit exceeded: Too many requests to OpenAI API")
        return None
    
    except openai.APIError as e:
        logger.error(f"OpenAI API error: {e}")
        return None
    
    except Exception as e:
        logger.error(f"Unexpected error during API call: {e}")
        return None


def set_model(model_name: str) -> None:
    """
    Change the LLM model to use.
    
    Args:
        model_name: Model identifier (e.g., 'gpt-3.5-turbo', 'gpt-4')
    """
    os.environ['OPENAI_MODEL'] = model_name
    logger.info(f"Model changed to: {model_name}")


def get_available_models() -> List[str]:
    """
    Get list of commonly available models.
    
    Returns:
        List of model names
    """
    return [
        'gpt-4',
        'gpt-4-32k',
        'gpt-3.5-turbo',
        'gpt-3.5-turbo-16k',
    ]


def think_with_functions(
    prompt: str,
    functions: List[Dict] = None,
    system_prompt: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    model: Optional[str] = None
) -> Dict:
    """
    Send a prompt to the LLM with function calling capability.
    
    Allows the LLM to request execution of available functions/skills
    and integrates results back into the conversation.
    
    Args:
        prompt: User's text input/question
        functions: List of function definitions for the LLM
        system_prompt: Optional custom system prompt
        temperature: Optional creativity level
        max_tokens: Optional max response length
        model: Optional model name
    
    Returns:
        Dict with keys:
            'response': Final text response
            'function_calls': List of executed functions and results
            'success': Whether the request succeeded
    """
    
    if not prompt or not isinstance(prompt, str):
        logger.error("Invalid prompt: must be a non-empty string")
        raise ValueError("Prompt must be a non-empty string")
    
    config = BrainConfig()
    
    if not config.api_key:
        logger.error("OpenAI API key not configured")
        raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY in .env")
    
    use_system_prompt = system_prompt or config.system_prompt
    use_temperature = temperature if temperature is not None else config.temperature
    use_max_tokens = max_tokens or config.max_tokens
    use_model = model or config.model
    
    try:
        logger.info(f"Sending prompt with functions to {use_model}: {prompt[:100]}...")
        
        # Initial request to LLM
        messages = [
            {"role": "system", "content": use_system_prompt},
            {"role": "user", "content": prompt}
        ]
        
        client = openai.OpenAI(api_key=config.api_key)
        
        params = {
            "model": use_model,
            "messages": messages,
            "temperature": use_temperature,
            "max_tokens": use_max_tokens
        }
        
        # Add functions if provided
        if functions:
            params["tools"] = functions
            params["tool_choice"] = "auto"
        
        response = client.chat.completions.create(**params)
        
        function_calls = []
        assistant_message = response.choices[0].message
        
        # Check if LLM requested a function call
        if hasattr(assistant_message, 'tool_calls') and assistant_message.tool_calls:
            for tool_call in assistant_message.tool_calls:
                logger.info(f"LLM requested function: {tool_call.function.name}")
                function_calls.append({
                    'name': tool_call.function.name,
                    'args': tool_call.function.arguments
                })
        
        # Extract final response
        final_response = assistant_message.content or 'No response generated'
        
        return {
            'response': final_response,
            'function_calls': function_calls,
            'success': True
        }
        
    except openai.AuthenticationError:
        logger.error("Authentication failed: Invalid API key")
        return {'response': None, 'function_calls': [], 'success': False}
    
    except openai.RateLimitError:
        logger.error("Rate limit exceeded: Too many requests to OpenAI API")
        return {'response': None, 'function_calls': [], 'success': False}
    
    except openai.APIError as e:
        logger.error(f"OpenAI API error: {e}")
        return {'response': None, 'function_calls': [], 'success': False}
    
    except Exception as e:
        logger.error(f"Unexpected error during function call API request: {e}")
        return {'response': None, 'function_calls': [], 'success': False}


if __name__ == "__main__":
    """
    Test the brain module directly.
    """
    
    # Configure logging for testing
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("=== MIND Brain Module Test ===\n")
    
    # Initialize brain
    print("Initializing brain...")
    if not initialize_brain():
        print("✗ Failed to initialize brain. Check your .env file and API key.")
        print("\nMake sure you have:")
        print("1. Created a .env file in the project root")
        print("2. Added: OPENAI_API_KEY=your_key_here")
        exit(1)
    
    print("✓ Brain initialized successfully\n")
    
    # Test 1: Simple question
    print("Test 1: Simple question")
    print("-" * 50)
    question1 = "What is the capital of France?"
    print(f"Question: {question1}")
    response1 = think(question1)
    if response1:
        print(f"Answer: {response1}\n")
    else:
        print("✗ No response received\n")
    
    # Test 2: Creative prompt
    print("Test 2: Creative prompt")
    print("-" * 50)
    question2 = "Tell me a short, funny joke about programming."
    print(f"Question: {question2}")
    response2 = think(question2)
    if response2:
        print(f"Answer: {response2}\n")
    else:
        print("✗ No response received\n")
    
    # Test 3: With custom parameters
    print("Test 3: Custom parameters (lower creativity)")
    print("-" * 50)
    question3 = "Explain quantum computing in one sentence."
    print(f"Question: {question3}")
    response3 = think(question3, temperature=0.3, max_tokens=100)
    if response3:
        print(f"Answer: {response3}\n")
    else:
        print("✗ No response received\n")
    
    # Test 4: With conversation context
    print("Test 4: Conversation with context")
    print("-" * 50)
    conversation = [
        {"role": "user", "content": "I like Python"},
        {"role": "assistant", "content": "Python is a great programming language! It's known for being beginner-friendly and versatile."}
    ]
    question4 = "Why do you think that?"
    print(f"Context: User said 'I like Python'")
    print(f"Assistant responded appropriately")
    print(f"Follow-up: {question4}")
    response4 = think_with_context(question4, conversation_history=conversation)
    if response4:
        print(f"Answer: {response4}\n")
    else:
        print("✗ No response received\n")
    
    print("Tests completed!")
