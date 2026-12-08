# Terminal Coding Agent

A command-line coding assistant built with Python and the OpenAI Responses API. It can inspect and modify files in the working directory, and run Python files there.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Setup

From the project root, create a `.env` file and add your API key:

```env
OPENAI_API_KEY=your_api_key_here
```

Sync the project dependencies:

```powershell
uv sync
```

## Use the agent

Run the agent with a quoted prompt:

```powershell
uv run main.py "Find and fix the bug in the working directory, then run the relevant example."
```

Add `--verbose` after the prompt to display function arguments and token usage:

```powershell
uv run main.py "List the working directory files" --verbose
```

Available tools can list files, read files, write files, and execute Python files within that directory.


## Run tests

```powershell
uv run pytest
```

## Project layout

- `main.py` - command-line agent and tool-calling loop
- `prompts.py` - system instructions for the agent
- `call_function.py` - tool schemas and function dispatch
- `tools/` - file listing, file reading, file writing, and Python execution tools
- `tests/` - tests for the tools
