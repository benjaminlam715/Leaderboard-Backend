# Python Script Project

This is a small project for testing and debugging a standalone Python script.
It uses only the Python standard library plus the repository's existing
`pytest` dependency.

## Run the script

Analyze text passed directly:

```bash
python -m python_script_project.script "Hello debugging"
```

Analyze a UTF-8 text file:

```bash
python -m python_script_project.script --file path/to/input.txt
```

The script prints a JSON summary containing character, word, line, and longest
word statistics.

## Run tests

From the repository root:

```bash
pytest python_script_project/tests
```

## Debugging tips

- Set a breakpoint in `analyze_text` to inspect the core logic.
- Set a breakpoint in `main` to step through argument parsing and output.
- Use the tests in `python_script_project/tests/test_script.py` as repeatable
  debugging scenarios.
