"""
Reusable setup for every notebook in this repo.

Import this once at the top of a notebook to load environment variables
and get a ready-to-use Anthropic client:

    import sys, os
    sys.path.append(os.path.abspath(os.path.join(os.getcwd(), "..", "..")))
    from shared.setup import client, MODEL
"""

from pathlib import Path

from dotenv import load_dotenv
import anthropic

# The .env file lives at the repo root, one level above this file's folder,
# regardless of which notebook's working directory imports this module.
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

# anthropic.Anthropic() reads the ANTHROPIC_API_KEY env var automatically.
client = anthropic.Anthropic()

# The model used across all notebooks in this repo.
# Haiku is the cheapest tier — fine for exercises and keeps API costs low.
MODEL = "claude-haiku-4-5-20251001"

print("Setup complete — Anthropic client initialized.")
print(f"Using model: {MODEL}")
