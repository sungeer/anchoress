import textwrap

from src import utils
from src.llm import chat
from src.memory import Memory
from src.tool import run_bash


def run(user_input, memory: Memory, max_steps: int = 100) -> str:
    for step in range(1, max_steps + 1):
        user_message = {'role': 'user', 'content': user_input}
        memory.add(user_message)

        print(f'* [step-{step}] touch llm, start', flush=True)

        content = chat(memory)

        assistant_message = {
            'role': 'assistant',
            'content': content
        }
        memory.add(assistant_message)

        kind, payload = utils.parse(content)

        if kind == 'final':
            print(f'* [step-{step}] final, end', flush=True)
            return payload

        if kind == 'invalid':
            print(f'* [step-{step}] invalid reply, retry', flush=True)
            user_input = textwrap.dedent('''
                <tool_result>
                回复格式错误：首行必须是独占一行的 ```tool 或 ```final。请按要求重发。
                </tool_result>
            ''').strip()
            continue

        command = payload

        print(f'* [step-{step}] tool command, command={command[:100]}', flush=True)

        try:
            output = run_bash(command)
        except Exception as exc:
            print(f'* [step-{step}] tool error, error={exc}', flush=True)
            user_input = textwrap.dedent(f'''
                <tool_result>
                Bash 命令执行失败，失败信息如下：
                {exc}
                </tool_result>
                请根据以上结果继续回答用户的问题。
            ''').strip()
            continue

        print(f'* [step-{step}] tool result, result={output[:100]}', flush=True)

        user_input = textwrap.dedent(f'''
            <tool_result>
            Bash 命令执行完毕，输出如下：
            {output}
            </tool_result>
            请根据以上结果继续判断：需要命令就输出 ```tool，否则输出 ```final。
        ''').strip()

    return f'* 已达工具调用上限（{max_steps} 轮），本轮中断。可以回复「继续」接着做。'
