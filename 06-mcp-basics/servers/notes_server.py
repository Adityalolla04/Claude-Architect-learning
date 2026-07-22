from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from pydantic import Field

mcp = FastMCP("Notes Server", log_level="ERROR")

notes: dict[str, str] = {
    "ideas": "Add dark mode. Look into a CLI progress bar.",
    "meeting-2026-07-19": "Discussed Q3 roadmap, decided to delay the migration.",
}


@mcp.tool(
    name="add_note",
    description="Create or overwrite a note with the given title and content.",
)
def add_note(
    title: str = Field(description="Short identifier for the note"),
    content: str = Field(description="The note's text content"),
) -> str:
    notes[title] = content
    return f"Saved note '{title}'."


@mcp.resource("notes://all", mime_type="application/json")
def list_notes() -> list[str]:
    """Return the titles of every note currently stored."""
    return list(notes.keys())


@mcp.resource("notes://{title}", mime_type="text/plain")
def read_note(title: str) -> str:
    """Return the content of a specific note by title."""
    if title not in notes:
        raise ValueError(f"No note titled '{title}'")
    return notes[title]


@mcp.prompt(
    name="summarize_notes",
    description="Ask Claude to summarize all notes into a short digest.",
)
def summarize_notes() -> list[base.Message]:
    joined = "\n\n".join(f"# {title}\n{content}" for title, content in notes.items())
    prompt = (
        "Summarize the following notes into a 3-bullet digest, "
        "one bullet per distinct topic:\n\n" + joined
    )
    return [base.UserMessage(prompt)]


if __name__ == "__main__":
    mcp.run(transport="stdio")
