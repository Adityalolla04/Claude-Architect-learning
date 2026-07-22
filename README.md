# Claude Architect Learning Journey

A hands-on, notebook-driven journey through the Claude Architect curriculum — learning to build with Claude from first API calls through advanced multi-server MCP architectures.

## What This Repo Covers

This repo is a structured set of Jupyter notebooks and exercises tracking progress through the Claude Architect courses:

- Using Claude Code as an agentic development tool
- Calling the Anthropic Messages API directly from Python
- Prompt engineering techniques for steering Claude's behavior
- Giving Claude tools to call and data to act on
- Working with images and multimodal inputs
- Building and connecting Model Context Protocol (MCP) servers
- Advanced, production-oriented MCP architectures

Each module has its own `notebooks/` folder for guided lessons and an `exercises/` folder for hands-on practice.

## Module List

| # | Module | Status |
|---|--------|--------|
| 01 | [Claude Code in Action](01-claude-code-in-action/) | ✅ Completed |
| 02 | [Web API](02-web-api/) | 🔄 In Progress |
| 03 | [Prompt Engineering](03-prompt-engineering/) | ⬜ Upcoming |
| 04 | [Tool Use](04-tool-use/) | ⬜ Upcoming |
| 05 | [Multimodal](05-multimodal/) | ⬜ Upcoming |
| 06 | [MCP Basics](06-mcp-basics/) | ⬜ Upcoming |
| 07 | [Advanced MCP](07-advanced-mcp/) | ⬜ Upcoming |

## Setup Instructions

### 1. Create and activate the virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install anthropic jupyter notebook python-dotenv
```

### 3. Configure your API key

Create a `.env` file in the repo root (already in `.gitignore`, so it never gets committed):

```
ANTHROPIC_API_KEY=your-actual-key-here
```

Get a key from the [Anthropic Console](https://console.anthropic.com/).

## How to Run Notebooks

Start Jupyter from the repo root so the kernel can resolve paths consistently across modules:

```bash
jupyter notebook
```

Then open any notebook under a module's `notebooks/` folder. Every notebook starts by adding the repo root to `sys.path` and importing the shared client setup:

```python
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), "..", "..")))
from shared.setup import client, MODEL
```

`shared/setup.py` loads `.env` and initializes `client = anthropic.Anthropic()` once, so every notebook starts from the same ready-to-use client.
