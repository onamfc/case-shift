"""Tests for CLI interface."""

import pytest
from click.testing import CliRunner
from caseshift.cli import main, colorize


@pytest.fixture
def runner():
    return CliRunner()


class TestCLIBasic:
    def test_single_argument(self, runner):
        result = runner.invoke(main, ["helloWorld", "--to", "snake"])
        assert result.exit_code == 0
        assert "hello_world" in result.output

    def test_quiet_mode(self, runner):
        result = runner.invoke(main, ["helloWorld", "--to", "snake", "--quiet"])
        assert result.exit_code == 0
        assert result.output.strip() == "hello_world"

    def test_detect_flag(self, runner):
        result = runner.invoke(main, ["helloWorld", "--to", "snake", "--detect"])
        assert result.exit_code == 0
        assert "Detected: camel" in result.output

    def test_stdin_input(self, runner):
        result = runner.invoke(main, ["--to", "snake"], input="helloWorld")
        assert result.exit_code == 0
        assert "hello_world" in result.output

    def test_batch_mode(self, runner):
        result = runner.invoke(main, ["--to", "snake", "--batch"], input="helloWorld\nfooBar\n")
        assert result.exit_code == 0
        assert "hello_world" in result.output
        assert "foo_bar" in result.output


class TestCLIErrors:
    def test_no_input(self, runner):
        result = runner.invoke(main, ["--to", "snake"])
        assert result.exit_code == 1
        assert "Error" in result.output

    def test_empty_stdin(self, runner):
        result = runner.invoke(main, ["--to", "snake"], input="")
        assert result.exit_code == 1

    def test_invalid_target(self, runner):
        result = runner.invoke(main, ["hello", "--to", "invalid"])
        assert result.exit_code != 0


class TestColorize:
    def test_colorize_output(self):
        result = colorize("hello", "world")
        assert "hello" in result
        assert "world" in result
