# My First AI Agent

A small Python example that sends a question to a local Qwen 2.5 language model through [Ollama](https://ollama.com/) and uses a tool-style system prompt.

The included prompt teaches the model how to request a `get_weather` action. This project does not currently call a weather API or execute tools; it demonstrates the prompt and response format.

## Requirements

- Python 3.11 or newer
- [Ollama](https://ollama.com/download) installed and running
- The `qwen2.5:1.5b` Ollama model

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/biruksendeku/my-first-ai-agent.git
   cd my-first-ai-agent
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the Ollama Python package:

   ```bash
   python -m pip install ollama
   ```

4. Download the model used by the example:

   ```bash
   ollama pull qwen2.5:1.5b
   ```

## Run

Start Ollama, then run:

```bash
python index.py
```

The script asks the model: "What's the weather in London?"

## Project Structure

- `index.py` - Sends the system prompt and user question to Ollama.
- `SYSTEM_PROMPT.py` - Defines the example tool-use instructions.
- `pyproject.toml` - Black formatting configuration for Python 3.11.

## Customize

Change the model or question in `index.py`:

```python
model="qwen2.5:1.5b"
```

```python
{"role": "user", "content": "What's the weather in London?"}
```

To add real tool execution, implement the `get_weather` action described in `SYSTEM_PROMPT.py`, retrieve data from a weather API, and send the observation back to the model before requesting its final answer.
