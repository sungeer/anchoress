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
        command = rest.rstrip()
        if command.endswith('```'):
            command = command[:-3]
        command = command.strip()
        return ('tool', command) if command else ('invalid', '')

    return 'invalid', ''
