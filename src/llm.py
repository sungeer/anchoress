"""优先调整 temperature，top_p 作为辅助微调
top_p = 0.95
代码生成/修改/重构 temperature 0.1 ~ 0.3
文档读写/信息抽取 temperature 0.2 ~ 0.4
代码解释/方案讨论 temperature 0.4 ~ 0.6
"""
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
        'top_p': 0.95,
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
