# Environment Setup

## Overview — Why This Matters

Before you can build anything with AI, you need a working development environment. This module gets you from zero to a running Python app that talks to an LLM — in under 10 minutes.

By the end, you'll have:

- A Python project with a virtual environment managed by `uv`
- The OpenAI SDK installed
- Your API key stored securely (not hardcoded, not committed to git)
- A working script that sends a prompt and gets a response

This is the foundation for every code example in the rest of the curriculum.

---

## 1. Prerequisites

| Requirement | Why | How to Check |
|-------------|-----|-------------|
| **Python 3.10+** | Required by the OpenAI SDK and modern type hints | `python3 --version` |
| **uv** | Fast Python package and environment manager | `uv --version` |
| **A terminal** | You'll run commands and scripts | Terminal (macOS), Command Prompt / PowerShell (Windows) |
| **An OpenAI API key** | Authenticates your API requests | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |

---

## 2. Project Setup

### 2.1 Install Homebrew (macOS)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Verify: `brew --version`

### 2.2 Install Python

**macOS (Homebrew):**

```bash
brew install python
```

Verify the installation:

```bash
python3 --version
```

### 2.3 Install `uv`

If you don't already have `uv`, install it first:

**macOS (Homebrew):**

```bash
brew install uv
```

**Windows (PowerShell):**

```powershell
winget install --id=astral-sh.uv -e
```

**Cross-platform installer:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2.4 Initialize the Project

```bash
mkdir ai-engineering
cd ai-engineering
uv init .
```

`uv init .` sets up a proper Python project in the current directory. Your project structure will look like this:

```
ai-engineering/
├── .venv/               # Virtual environment (don't commit)
├── .python-version      # Pinned Python version
├── pyproject.toml       # Project manifest and dependencies
└── main.py              # Starter script
```

It creates:

- `pyproject.toml` — the standard Python project manifest (dependencies, metadata, Python version)
- `.venv/` — an isolated virtual environment
- `.python-version` — pins the Python version for reproducibility
- `main.py` — a starter script with boilerplate code

The generated `main.py` looks like this:

```python
def main():
    print("Hello from aie-setup!")


if __name__ == "__main__":
    main()
```

We'll replace this with our actual LLM call in [Section 5](#5-your-first-llm-call).

This is better than a bare `uv venv` because `pyproject.toml` is the modern standard for Python projects. It replaces `requirements.txt` and gives you lockfile support, scripts, and metadata — all in one file.

---

## 3. Install Dependencies

```bash
uv add openai python-dotenv
```

| Package | Purpose |
|---------|---------|
| `openai` | Official Python SDK for the OpenAI API (also works with compatible providers) |
| `python-dotenv` | Loads environment variables from a `.env` file so you don't hardcode secrets |

`uv add` installs the packages and records them in `pyproject.toml` under `[project.dependencies]`. It also generates a `uv.lock` lockfile that pins exact versions for reproducibility. Anyone cloning the project just runs:

```bash
uv sync
```

---

## 4. Secure Your API Key

### 4.1 Create a `.env` File

```bash
# .env
OPENAI_API_KEY=sk-proj-your-key-here
```

Replace `sk-proj-your-key-here` with your actual key.

### 4.2 Getting an OpenAI API Key

If you don't have an API key yet, generate one from the [OpenAI Platform](https://platform.openai.com):

1. Go to [platform.openai.com](https://platform.openai.com) and sign up (or log in if you already have an account).
2. Once logged in, click on **API keys** in the left sidebar — or go directly to [platform.openai.com/api-keys](https://platform.openai.com/api-keys).
3. Click **"Create new secret key"**.
4. Give it a descriptive name (e.g., `ai-engineering-course`) so you can identify it later.
5. Copy the key immediately and paste it into your `.env` file. OpenAI will **not** show it again after you close the dialog.
6. If you're on a free trial, you're good to go. Otherwise, add billing credits at [platform.openai.com/settings/organization/billing](https://platform.openai.com/settings/organization/billing) — the `gpt-4o-mini` model used in this course costs fractions of a cent per call.

### 4.3 Why This Matters

| Practice | Risk if Ignored |
|----------|----------------|
| Never hardcode API keys in source code | Keys end up in git history, visible to anyone with repo access |
| Never commit `.env` files | Leaked keys can be exploited within minutes by automated scrapers |
| Use `.gitignore` from day one | Prevents accidental commits — fixing leaked keys after the fact is painful |

The OpenAI SDK automatically reads `OPENAI_API_KEY` from the environment. Using `python-dotenv` loads your `.env` file into the environment so this works seamlessly during local development.

---

## 5. Your First LLM Call

Open the `main.py` that `uv init` generated and replace its contents with:

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello and confirm this setup works."}
    ]
)

print(response.choices[0].message.content)
```

Run it:

```bash
uv run python main.py
```

You should see something like:

```
Hello! Your setup is working perfectly. You've successfully connected to the
OpenAI API and received a response. You're all set to start building!
```

The exact wording will vary (LLMs are non-deterministic), but any coherent response means your environment is working.

### Try a Different System Prompt

The `system` message shapes the model's behavior. Here's the same call, but with the model acting as a senior doctor:

```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a senior doctor with 20 years of clinical experience across internal medicine, diagnostics, and patient care."},
        {"role": "user", "content": "What are the key differences between Type 1 and Type 2 diabetes in terms of onset, cause, and treatment?"}
    ]
)

print(response.choices[0].message.content)
```

Notice how the same model produces a very different response — more clinical, structured, and authoritative — just by changing the system prompt. This is the core idea behind prompt engineering, which we'll explore in depth in the next module.

---

## 6. Jupyter Notebooks (Optional)

This course also includes notebooks in the `notebooks/` directory. To work with them locally, install Jupyter into the same environment:

```bash
uv add jupyterlab notebook jupyter-server
```

Start the notebook server from the project root:

```bash
uv run jupyter notebook
```

If you prefer the lower-level server command:

```bash
uv run jupyter server
```

Either command will give you a local URL you can open in your browser to work through the notebooks.

---

## 7. Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `AuthenticationError: Incorrect API key` | Wrong or missing key in `.env` | Double-check the key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys). Make sure `.env` has no extra spaces or quotes around the value. |
| `ModuleNotFoundError: No module named 'openai'` | SDK not installed, or wrong Python environment | Run `uv add openai` and make sure you're using the project's environment (`uv run ...` or an activated `.venv`). |
| `ModuleNotFoundError: No module named 'dotenv'` | `python-dotenv` not installed | Run `uv add python-dotenv`. The package name has a hyphen, the import uses `dotenv`. |
| `RateLimitError` | Too many requests or insufficient credits | Add credits at [platform.openai.com/settings/organization/billing](https://platform.openai.com/settings/organization/billing). |
| `Connection error` / timeout | Network issue or firewall | Check your internet connection. Corporate firewalls may block `api.openai.com`. |
