from src import utils


def test_parse_tool():
    assert utils.parse('```tool\nls -la\n```') == ('tool', 'ls -la')


def test_parse_tool_multiline():
    content = '```tool\ncat > a.txt <<\'EOF\'\nhello\nEOF\n```'
    assert utils.parse(content) == ('tool', "cat > a.txt <<'EOF'\nhello\nEOF")


def test_parse_tool_missing_close():
    assert utils.parse('```tool\nls -la') == ('invalid', '')


def test_parse_tool_empty():
    assert utils.parse('```tool\n```') == ('invalid', '')


def test_parse_final():
    assert utils.parse('```final\n答案在这里') == ('final', '答案在这里')


def test_parse_final_inner_fence():
    content = '```final\n示例：\n```text\nls\n```\n结束'
    assert utils.parse(content) == ('final', '示例：\n```text\nls\n```\n结束')


def test_parse_final_empty():
    assert utils.parse('```final\n') == ('invalid', '')


def test_parse_no_marker():
    assert utils.parse('```bash\nls\n```') == ('invalid', '')
    assert utils.parse('直接回答') == ('invalid', '')
    assert utils.parse(None) == ('invalid', '')


def test_parse_marker_not_first_line():
    assert utils.parse('说明\n```final\n答案') == ('invalid', '')


def test_parse_case_and_padding():
    assert utils.parse('  ```TOOL \nls\n```') == ('tool', 'ls')
    assert utils.parse('  ```Final \n答案') == ('final', '答案')
