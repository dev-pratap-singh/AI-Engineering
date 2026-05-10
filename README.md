# AI Engineering — Course Repository

> **Companion code for the Udemy course _AI Engineering_.**
> Course link: _coming soon_ &nbsp;·&nbsp; Instructor: Dev Pratap Singh

This repo contains every code example, notebook, and dataset used in the course. The goal is simple: take you from "I've heard of LLMs" to **building, evaluating, and shipping production-grade AI systems** — using the same tools and patterns used at real AI companies.

---

## Who This Course Is For

- Software engineers who want to add AI to their toolkit
- Backend / data engineers building LLM-powered features at work
- Tech leads evaluating what's possible (and what isn't) with current models
- Anyone who has played with ChatGPT and wants to understand what's happening under the hood — and how to build it themselves

**Prerequisites:** Comfort with Python (functions, classes, `pip` / virtual envs). No prior ML experience required.

---

## What You'll Learn

By the end of the course you'll be able to:

- Write prompts that reliably produce the output you want — and know *why* they work
- Pick the right model for the job (cost vs. latency vs. capability)
- Build evaluation pipelines so you can ship with confidence instead of vibes
- Use embeddings for semantic search, clustering, and recommendation
- Build a working RAG (Retrieval-Augmented Generation) system over your own documents
- Build agents — LLMs that use tools and take actions in a loop

---

## Course Outline

| # | Module | What's Inside |
|---|--------|---------------|
| 00 | [Environment Setup](00-Setup.md) | Install `uv`, set up a Python project, secure your API key, run your first LLM call |
| 01 | [Prompt Engineering](Code-Notebooks/01-Prompts.ipynb) | Zero-shot, few-shot, chain-of-thought, role prompting, structured outputs, prompt patterns that work |
| 02 | [Foundation Models](Code-Notebooks/02-Models.ipynb) | Comparing models, tuning `temperature` / `top_p`, streaming, token usage, GPU memory math |
| 03 | [Evaluation & Benchmarking](Code-Notebooks/03-Evals.ipynb) | Golden datasets, exact match, token F1, LLM-as-judge, reusable eval pipelines |
| 05 | [Embeddings](Code-Notebooks/05-Embeddings.ipynb) | Vectors, cosine similarity, semantic search, visualization, cross-lingual retrieval |
| 06a | [RAG (Pure Python)](Code-Notebooks/06-Document-Processing-Python.ipynb) | RAG from scratch with just `numpy` and BM25 — no frameworks |
| 06b | [RAG (LlamaIndex)](Code-Notebooks/06-Document-Processing.ipynb) | Production RAG with LlamaIndex, with iterative improvement guided by RAGAS metrics |
| 07 | [Agents](Code-Notebooks/07-Agents.ipynb) | The ReAct loop, tool use, function calling, building agents from first principles |

> Chapter 04 (Tool Use / Function Calling) is taught as part of the Agents notebook (07) since they share the same primitives.

---

## Repository Structure

```
AI-Engineering/
├── 00-Setup.md                  # Environment setup walkthrough
├── main.py                      # First "hello LLM" script from setup
├── pyproject.toml               # Project manifest (uv-managed)
├── uv.lock                      # Locked dependency versions
├── Code-Notebooks/
│   ├── 01-Prompts.ipynb
│   ├── 02-Models.ipynb
│   ├── 03-Evals.ipynb
│   ├── 05-Embeddings.ipynb
│   ├── 06-Document-Processing-Python.ipynb
│   ├── 06-Document-Processing.ipynb
│   ├── 07-Agents.ipynb
│   ├── ragas_eval_worker.py     # Subprocess worker for RAGAS evals
│   ├── requirements.txt         # Notebook-specific dependencies
│   └── data/
│       ├── constitution_of_india.pdf
│       └── constitution_of_india.txt
└── the-anatomy-of-an-o1-prompt.jpeg
```

---

## Quick Start

> All commands below are run from the **project root** (`AI-Engineering/`). Don't `cd` into `Code-Notebooks/` — the `.env` file, virtual environment, and `pyproject.toml` all live at the root, and the notebooks are designed to run with that as your working directory.

### 1. Clone the repo

```bash
git clone <repo-url>
cd AI-Engineering
```

### 2. Install `uv` (fast Python package manager)

```bash
# macOS
brew install uv

# Windows
winget install --id=astral-sh.uv -e

# Cross-platform
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Create the virtual environment & install core dependencies

```bash
uv sync
```

This creates a `.venv/` in the project root and installs the core deps from `pyproject.toml` (OpenAI SDK, python-dotenv, Jupyter).

### 4. Install the notebook dependencies

The notebooks need extra libraries (LlamaIndex, RAGAS, pymupdf, scikit-learn, etc.). Install them into the same `.venv` with:

```bash
uv pip install -r Code-Notebooks/requirements.txt
```

### 5. Add your OpenAI API key

Create a `.env` file in the **project root** (not inside `Code-Notebooks/`):

```bash
OPENAI_API_KEY=sk-proj-your-key-here
```

Get a key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys).

> **Why root?** Both `main.py` and every notebook call `load_dotenv()`, which walks **up** the directory tree to find `.env`. One `.env` at the root works for everything — no need to copy it into `Code-Notebooks/`.

### 6. Run the hello-world script

```bash
uv run python main.py
```

You should see a friendly response from the model. If you do, your environment is ready.

### 7. Open the notebooks

Start Jupyter from the **project root**:

```bash
uv run jupyter notebook
```

Then navigate into `Code-Notebooks/` in the file tree and start with `01-Prompts.ipynb`. Cells in chapter 06 reference `data/constitution_of_india.pdf` — these paths are relative to the notebook's folder, so opening the notebook from `Code-Notebooks/` works as-is.

> **Full walkthrough:** See [00-Setup.md](00-Setup.md) for a step-by-step guide with troubleshooting.

---

## Cost Expectations

This course uses OpenAI's APIs. The default models (`gpt-4o-mini`, `text-embedding-3-small`) are **extremely cheap** — running every notebook end-to-end typically costs well under **$1 USD** in API credits. The most expensive notebook is the RAG / RAGAS one, which evaluates many examples.

Add credits at [platform.openai.com/settings/organization/billing](https://platform.openai.com/settings/organization/billing). $5 is more than enough for the entire course.

---

## Course Resources

- **Udemy course:** _coming soon_
- **Discussion / Q&A:** Use the Udemy Q&A tab for course questions
- **Bug reports / PRs:** Open an issue on this repo

---

## License

Code in this repository is provided for educational use alongside the Udemy course. See `LICENSE` for details.

---

## Acknowledgements

- The Constitution of India PDF used in the RAG chapters is in the public domain.
- The "anatomy of an o1 prompt" diagram is referenced in the prompts chapter.
- Built with [OpenAI](https://platform.openai.com), [LlamaIndex](https://docs.llamaindex.ai/), [RAGAS](https://docs.ragas.io/), and [uv](https://docs.astral.sh/uv/).
