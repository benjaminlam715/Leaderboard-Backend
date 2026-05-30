import json

import pytest

from python_script_project.script import TextStats, analyze_text, main, read_text_input


def test_analyze_text_counts_words_lines_and_characters():
    text = "Hello world\nDebug this script!"

    stats = analyze_text(text)

    assert stats == TextStats(
        characters=30,
        words=5,
        lines=2,
        longest_word="script",
    )


def test_analyze_text_handles_empty_text():
    assert analyze_text("") == TextStats(
        characters=0,
        words=0,
        lines=0,
        longest_word="",
    )


def test_read_text_input_rejects_multiple_sources():
    with pytest.raises(ValueError, match="either text or --file"):
        read_text_input("hello", "input.txt")


def test_main_prints_json_summary(capsys):
    exit_code = main(["hello debugger"])

    output = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert output == {
        "characters": 14,
        "longest_word": "debugger",
        "lines": 1,
        "words": 2,
    }
