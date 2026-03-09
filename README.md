# Simple Calculator MCP Server

A basic MCP (Model Context Protocol) server built with [FastMCP](https://github.com/jlowin/fastmcp), providing simple math and dice-rolling tools. Deployed via FastMCP Cloud and usable directly from Claude Desktop.

---

## Tools

| Tool | Description | Parameters |
|------|-------------|------------|
| `add_numbers` | Adds two integers | `a: int`, `b: int` |
| `roll_dice` | Rolls N six-sided dice | `num_dice: int` (default: 1) |

## Resources

| URI | Description |
|-----|-------------|
| `info://server` | Returns server metadata as JSON |

---

## Setup & Local Development

### Prerequisites
- [uv](https://docs.astral.sh/uv/) package manager
- Python 3.10+

### Install dependencies

```bash
uv sync
```

### Run locally

```bash
uv run main.py
```

Server starts at `http://localhost:8000`.

### Inspect with MCP Inspector

```bash
uv run fastmcp dev inspector main.py
```

---

## Deployment (FastMCP Cloud)

1. Push this repo to GitHub.
2. Go to [FastMCP Cloud](https://fastmcp.com) and link your GitHub repository.
3. FastMCP Cloud will automatically deploy the server and give you a public URL.

**Live server URL:** `https://ranbir-corp.fastmcp.app/mcp`

---

## Connect from Claude Desktop

1. Open **Claude Desktop** → Settings
2. Go to **Connectors** → **Add custom connector**
3. Paste the server URL: `https://ranbir-corp.fastmcp.app/mcp`
4. Give it a name (e.g. `Calculator`)
5. Click **Connect**

Claude can now use the `add_numbers` and `roll_dice` tools directly in chat.

---

## Project Structure

```
.
├── main.py          # MCP server definition
├── pyproject.toml   # Project dependencies
└── README.md
```
