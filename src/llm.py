from src import settings
from src.http import httpx
from src.memory import Memory


def chat(memory: Memory) -> str:
    url = 'https://api.deepseek.com/chat/completions'

    headers = {
        'Authorization': f'Bearer {settings.LLM_KEY}',
        'Content-Type': 'application/json'
    }

    messages: list = memory.get_messages()

    payload = {
        'model': settings.LLM_MODEL,
        'messages': messages,
        'temperature': 0.2,
        'top_p': 1.0,
        'stream': False,
        'thinking': {
            'type': 'enabled'  # 'disabled'
        },
        'reasoning_effort': 'high',
    }

    client = httpx.get_client()

    response = client.post(url, headers=headers, json=payload)
    data = response.json()

    choices = data.get('choices')
    choice, *_ = choices

    message = choice.get('message')

    content = message.get('content')

    return content
