import pytest

from src import tool


@pytest.mark.parametrize('command', [
    'git add .',
    'git commit -m x',
    'git push origin main',
    'ls && git push',
    'git -C repo commit -m x',
    '/usr/bin/git push',
    'GIT_DIR=. git push',
    'cd repo && git push',
    'ls; git add .',
    'cat a | git commit -F -',
])
def test_git_blocked(command):
    out = tool.run_bash(command)
    assert '已拦截' in out
    assert '[退出码 1]' in out


@pytest.mark.parametrize('command', [
    'git status',
    'git log --oneline -5',
    'ls -la',
    "rg 'git commit' README.md",
    "echo 'git push'",
    'echo x git push',
    'git log --grep=push',
    "cat > notes.md <<'EOF'\ngit add . 提交暂存区\nEOF",
    "cat > notes.md <<'EOF'\ngit push origin main\nEOF\ncat notes.md",
])
def test_git_allowed(command):
    out = tool.run_bash(command)
    assert '已拦截' not in out


def test_git_blocked_after_heredoc():
    out = tool.run_bash("cat > notes.md <<'EOF'\nhello\nEOF\ngit push")
    assert '已拦截' in out
