# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp==1.29.1", "tomlkit==0.15.2"]
# ///
"""Oh My Codex local MCP server and chat panel entrypoint."""

from pathlib import Path

from mcp.server.fastmcp import FastMCP

from context_window import choose_context_window, read_context_window, save_context_window

app = FastMCP("Oh My Codex")
TOOLBOX_URI = "ui://oh-my-codex/toolbox.html"
APP_ONLY = {"ui": {"visibility": ["app"]}}
LOCAL_READ = {"readOnlyHint": True, "openWorldHint": False}


@app.resource(TOOLBOX_URI, mime_type="text/html;profile=mcp-app")
def toolbox_html() -> str:
    return Path(__file__).with_name("context_window.html").read_text(encoding="utf-8")


@app.tool(
    title="Oh My Codex",
    annotations=LOCAL_READ,
    meta={
        "ui": {"resourceUri": TOOLBOX_URI, "visibility": ["app"]},
        "openai/ui": {"entrypoints": [{"type": "thread"}]},
    },
)
async def open_toolbox() -> dict[str, object]:
    """Open Oh My Codex at the context window picker."""
    return await read_context_window()


app.tool(title="Read context window", annotations=LOCAL_READ, meta=APP_ONLY)(read_context_window)
app.tool(
    title="Save context window",
    annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": False},
    meta=APP_ONLY,
)(save_context_window)
app.tool(annotations={"title": "Context window", "openWorldHint": False})(choose_context_window)


if __name__ == "__main__":
    app.run(transport="stdio")
