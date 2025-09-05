from __future__ import annotations

from unittest.mock import Mock

import pytest
from click.testing import CliRunner

from runchain.commands import cli


@pytest.fixture
def runner():
    """
    Click test runner.
    """
    return CliRunner()


@pytest.fixture
def home_dir(tmp_path, monkeypatch):
    """
    Set HOME to a temporary directory.
    """
    monkeypatch.setenv("HOME", str(tmp_path))
    return tmp_path


@pytest.fixture
def mock_subprocess(monkeypatch):
    """
    Mock subprocess.run for testing script execution.
    """
    mock = Mock()
    mock.return_value.returncode = 0
    monkeypatch.setattr("subprocess.run", mock)
    return mock


@pytest.fixture
def mock_crondir(monkeypatch):
    """
    Mock crondir.Crondir for testing cron scheduling.
    """
    mock_class = Mock()
    mock_instance = Mock()
    mock_class.return_value = mock_instance
    monkeypatch.setattr("runchain.chain.Crondir", mock_class)
    return mock_instance


@pytest.fixture
def test_script(tmp_path):
    """
    Create a test script file.
    """
    script_path = tmp_path / "test_script.sh"
    script_path.write_text("#!/bin/bash\necho 'Hello from test script'\n")
    return script_path


@pytest.fixture
def numbered_script(tmp_path):
    """
    Create a test script with NN- prefix.
    """
    script_path = tmp_path / "10-numbered.py"
    script_path.write_text("#!/usr/bin/env python3\nprint('Hello from numbered script')\n")
    return script_path


@pytest.fixture
def failing_script(tmp_path):
    """
    Create a test script that fails.
    """
    script_path = tmp_path / "fail_script.sh"
    script_path.write_text("#!/bin/bash\necho 'This will fail'\nexit 1\n")
    return script_path