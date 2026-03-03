# Todo Manager MCP Server

A personal todo list manager exposed as an **MCP (Model Context Protocol) server**. Connect any MCP-compatible AI client to manage your tasks through natural language.

---

## Project Structure

```
.
├── todo_app.py        ← Core todo logic (standalone, no MCP required)
├── mcp_server.py      ← Wraps todo_app as an MCP server
├── requirements.txt   ← Python dependencies
└── tasks.json         ← Auto-generated when tasks are added
```

---

## Features

- Add, complete, delete, and search tasks
- Tasks stored locally in `tasks.json`
- Exposed via MCP with:
  - **4 Tools** — `add_task`, `complete_task`, `delete_task`, `search_tasks`
  - **2 Resources** — `todo://tasks`, `todo://pending`
  - **2 Prompts** — `daily_summary`, `prioritize`

---

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/todo-mcp-server.git
cd todo-mcp-server
```

### 2. Create a virtual environment
```bash
python -m venv .venv
```

Activate it:
- **Windows:** `.venv\Scripts\Activate.ps1`
- **macOS/Linux:** `source .venv/bin/activate`

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the standalone app (optional test)
```bash
python todo_app.py
```

### 5. Start the MCP server
```bash
python mcp_server.py
```

---

## Connect to an AI Client

Add this to your MCP client's config (e.g. Claude Desktop, Cursor):

```json
{
  "mcpServers": {
    "todo-manager": {
      "command": "/absolute/path/to/.venv/Scripts/python",
      "args": ["/absolute/path/to/mcp_server.py"]
    }
  }
}
```

> On **macOS/Linux**, use `.venv/bin/python` instead.

---

## Requirements

- Python 3.10+
- `mcp[cli]`
