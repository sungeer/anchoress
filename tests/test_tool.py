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
])
def test_git_blocked(command):
    out = tool.run_bash(command)
    assert '已拦截' in out
    assert '[退出码 1]' in out


@pytest.mark.parametrize('command', [
    'git status',
    'git log --oneline -5',
    'ls -la',
])
def test_git_allowed(command):
    out = tool.run_bash(command)
    assert '已拦截' not in out
