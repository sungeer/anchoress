import re

_tool_close = re.compile(r'^```[ \t]*$', re.MULTILINE)


def parse(content: str) -> tuple[str, str]:
    text = (content or '').strip()
    if not text:
        return 'invalid', ''

    head, _, rest = text.partition('\n')
    head = head.strip().lower()

    if head == '```final':
        body = rest.strip()
        return ('final', body) if body else ('invalid', '')

    if head == '```tool':
        m = _tool_close.search(rest)
        if not m:
            return 'invalid', ''
        command = rest[:m.start()].strip()
        return ('tool', command) if command else ('invalid', '')

    return 'invalid', ''
