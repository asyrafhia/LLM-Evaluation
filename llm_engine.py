
import os
import httpx
from dotenv import load_dotenv

load_dotenv('.env')

URL_CUSTOM_LLM_APILOGY = os.getenv('URL_CUSTOM_LLM_APILOGY')
TOKEN_CUSTOM_LLM_APILOGY = os.getenv('TOKEN_CUSTOM_LLM_APILOGY')

URL_CUSTOM_LLM_K3S = os.getenv('URL_CUSTOM_LLM_APILOGY')
TOKEN_CUSTOM_LLM_K3S = os.getenv('TOKEN_CUSTOM_LLM_APILOGY')


async def make_async_api_call(url, token, payload):
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "x-api-key": token
    }
    async with httpx.AsyncClient(timeout=60.0, verify=False) as client:
        try:
            response = await client.post(url, json=payload, headers=headers)
            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            else:
                error_message = response.text
                print(f"API Error {response.status_code}: {error_message}")
                return {"error": f"API call failed with status {response.status_code}"}
        except Exception as e:
            print(f"Exception during API call: {e}")
            return {"error": str(e)}

async def telkomllm_evaluate_llm_response(prompt, conversation_history):
    """
    Calls TelkomLLM to evaluate an LLM response based on a prompt and conversation history.
    
    Args:
        prompt: The evaluation prompt or criteria
        conversation_history: The conversation history to evaluate (e.g., user-assistant pair)
    
    Returns:
        The evaluation result from the LLM
    """
    url = URL_CUSTOM_LLM_APILOGY
    token = TOKEN_CUSTOM_LLM_APILOGY
    print("URL and Token: ", url, token)
    payload = {
        "model": "telkom-ai-instruct",
        "messages": [
            {
                "role": "system",
                "content": prompt.format(
                    conversation_history=conversation_history
                )
            }
        ],
        "max_tokens": 2000,
        "temperature": 0,
        "stream": False
    }

    result = await make_async_api_call(url, token, payload)
    if isinstance(result, dict) and "error" in result:
        # Fallback to secondary endpoint
        result = await make_async_api_call(URL_CUSTOM_LLM_K3S, TOKEN_CUSTOM_LLM_K3S, payload)
    return result

async def telkomllm_evaluate_llm_response_new(prompt):
    """
    Calls TelkomLLM to evaluate an LLM response based on a prompt and conversation history.
    
    Args:
        prompt: The evaluation prompt or criteria
        conversation_history: The conversation history to evaluate (e.g., user-assistant pair)
    
    Returns:
        The evaluation result from the LLM
    """
    url = URL_CUSTOM_LLM_APILOGY
    token = TOKEN_CUSTOM_LLM_APILOGY
    payload = {
        "model": "telkom-ai-instruct",
        "messages": [
            {
                "role": "system",
                "content": prompt
            }
        ],
        "max_tokens": 2000,
        "temperature": 0.5,
        "stream": False
    }

    result = await make_async_api_call(url, token, payload)
    if isinstance(result, dict) and "error" in result:
        # Fallback to secondary endpoint
        result = await make_async_api_call(URL_CUSTOM_LLM_K3S, TOKEN_CUSTOM_LLM_K3S, payload)
    return result

async def telkomllm_evaluate_story(prompt):
    """
    Calls TelkomLLM to evaluate an LLM response based on a prompt and conversation history.
    
    Args:
        prompt: The evaluation prompt or criteria
        conversation_history: The conversation history to evaluate (e.g., user-assistant pair)
    
    Returns:
        The evaluation result from the LLM
    """
    url = URL_CUSTOM_LLM_APILOGY
    token = TOKEN_CUSTOM_LLM_APILOGY
    payload = {
        "model": "telkom-ai-instruct",
        "messages": [
            {
                "role": "system",
                "content": prompt
            }
        ],
        "max_tokens": 2000,
        "temperature": 0.5,
        "stream": False
    }

    result = await make_async_api_call(url, token, payload)
    if isinstance(result, dict) and "error" in result:
        # Fallback to secondary endpoint
        result = await make_async_api_call(URL_CUSTOM_LLM_K3S, TOKEN_CUSTOM_LLM_K3S, payload)
    return result

async def telkomllm_generate_conversation(prompt, theme_description):
    """
    Calls TelkomLLM to generate a conversation based on a theme.
    
    Args:
        prompt: The generation prompt
        theme_description: Description of the theme for conversation generation
    
    Returns:
        The generated conversation from the LLM
    """
    url = URL_CUSTOM_LLM_APILOGY
    token = TOKEN_CUSTOM_LLM_APILOGY
    payload = {
        "model": "telkom-ai-instruct",
        "messages": [
            {
                "role": "system",
                "content": prompt.format(
                    theme_description=theme_description
                )
            }
        ],
        "max_tokens": 2000,
        "temperature": 0.7,  # Higher temperature for more creative generation
        "stream": False
    }

    result = await make_async_api_call(url, token, payload)
    if isinstance(result, dict) and "error" in result:
        # Fallback to secondary endpoint
        result = await make_async_api_call(URL_CUSTOM_LLM_K3S, TOKEN_CUSTOM_LLM_K3S, payload)
    return result


async def telkomllm_generate_story(prompt, story_theme):
    """
    Calls TelkomLLM to generate a creative story based on a theme.
    
    Args:
        prompt: The generation prompt for story creation
        story_theme: Theme/topic for the story generation
    
    Returns:
        The generated story from the LLM
    """
    url = URL_CUSTOM_LLM_APILOGY
    token = TOKEN_CUSTOM_LLM_APILOGY
    payload = {
        "model": "telkom-ai-instruct",
        "messages": [
            {
                "role": "system",
                "content": prompt.format(
                    story_theme=story_theme
                )
            }
        ],
        "max_tokens": 3000,
        "temperature": 0.8,  # Higher temperature for more creative generation
        "stream": False
    }

    result = await make_async_api_call(url, token, payload)
    if isinstance(result, dict) and "error" in result:
        # Fallback to secondary endpoint
        result = await make_async_api_call(URL_CUSTOM_LLM_K3S, TOKEN_CUSTOM_LLM_K3S, payload)
    return result