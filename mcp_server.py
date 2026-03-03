"""
mcp_server.py — MCP Server wrapping the Todo App
=================================================
This file turns your simple todo app into an MCP server.

MCP has 3 main concepts:
  1. TOOLS     → Actions the AI can perform (add/complete/delete tasks)
  2. RESOURCES → Data the AI can read (like a live task list)
  3. PROMPTS   → Pre-written prompt templates the AI can use

Run this server:
    python mcp_server.py

Then connect any MCP-compatible AI client to it!
"""

import sys
import io

# Force UTF-8 stdout so Windows terminals don't crash on Unicode
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from mcp.server.fastmcp import FastMCP

# Import our standalone todo app
import todo_app

# ── Create the MCP Server ───────────────────────────────────
mcp = FastMCP(name="Todo Manager")


# ============================================================
# 1. TOOLS — Actions the AI can perform
# ============================================================
# Tools are like "functions" the AI can call.
# The AI sees the function name, docstring, and parameters,
# then decides when to call them.

@mcp.tool()
def add_task(title: str, priority: str = "medium") -> str:
    """
    Add a new task to the todo list.

    Args:
        title: Description of the task
        priority: Priority level — "low", "medium", or "high"
    """
    task = todo_app.add_task(title, priority)
    return f"Task added! ID: {task['id']}, Title: '{task['title']}', Priority: {task['priority']}"


@mcp.tool()
def complete_task(task_id: int) -> str:
    """
    Mark a task as completed.

    Args:
        task_id: The ID of the task to complete
    """
    task = todo_app.complete_task(task_id)
    if task:
        return f"Task '{task['title']}' marked as done!"
    return f"Task with ID {task_id} not found."


@mcp.tool()
def delete_task(task_id: int) -> str:
    """
    Delete a task from the todo list.

    Args:
        task_id: The ID of the task to delete
    """
    if todo_app.delete_task(task_id):
        return f"Task {task_id} deleted."
    return f"Task with ID {task_id} not found."


@mcp.tool()
def search_tasks(query: str) -> str:
    """
    Search for tasks by title.

    Args:
        query: Text to search for in task titles
    """
    results = todo_app.search_tasks(query)
    if not results:
        return f"No tasks found matching '{query}'."

    lines = [f"Found {len(results)} task(s) matching '{query}':"]
    for t in results:
        status = "[done]" if t["done"] else "[pending]"
        lines.append(f"  {status} [{t['id']}] {t['title']} ({t['priority']})")   
    return "\n".join(lines)


# ============================================================
# 2. RESOURCES — Data the AI can read
# ============================================================
# Resources are like "files" the AI can open and read.
# They provide context to the AI without it having to call a tool.
# The AI sees the URI and description, then reads them as needed.

@mcp.resource("todo://tasks")
def get_all_tasks() -> str:
    """
    A live view of ALL tasks (pending + completed).
    The AI can read this resource to understand the current state.
    """
    tasks = todo_app.get_all_tasks()
    if not tasks:
        return "No tasks yet. The todo list is empty!"

    lines = ["All Tasks:"]
    for t in tasks:
        status = "[done]" if t["done"] else "[pending]"
        lines.append(f"  {status} [{t['id']}] {t['title']} (Priority: {t['priority']}) - Created: {t['created_at']}")
    return "\n".join(lines)


@mcp.resource("todo://pending")
def get_pending_tasks() -> str:
    """
    A live view of only PENDING (not done) tasks.
    """
    tasks = todo_app.get_pending_tasks()
    if not tasks:
        return "All tasks are done! Nothing pending."

    lines = [f"Pending Tasks ({len(tasks)}):"]
    for t in tasks:
        lines.append(f"  [pending] [{t['id']}] {t['title']} (Priority: {t['priority']})")
    return "\n".join(lines)


# ============================================================
# 3. PROMPTS — Pre-written templates for the AI
# ============================================================
# Prompts give the AI ready-made instructions for common tasks.
# Think of them as "macros" or "shortcuts" for the AI.

@mcp.prompt()
def daily_summary() -> str:
    """
    Generate a daily summary of tasks.
    The AI will use this prompt to create a nice overview.
    """
    tasks = todo_app.get_all_tasks()
    pending = [t for t in tasks if not t["done"]]
    done = [t for t in tasks if t["done"]]

    return f"""Please summarize my todo list status:

Total tasks: {len(tasks)}
Pending: {len(pending)}
Completed: {len(done)}

Pending tasks:
{chr(10).join(f"- [{t['priority'].upper()}] {t['title']}" for t in pending) or "None!"}

Completed tasks:
{chr(10).join(f"- {t['title']}" for t in done) or "None yet."}

Give me a brief, encouraging summary of my progress and suggest what to focus on next.
"""


@mcp.prompt()
def prioritize() -> str:
    """
    Help the AI prioritize pending tasks.
    """
    pending = todo_app.get_pending_tasks()

    return f"""Here are my pending tasks. Please help me prioritize them 
and suggest an order to tackle them:

{chr(10).join(f"- [{t['priority'].upper()}] {t['title']}" for t in pending) or "No pending tasks!"}

Consider urgency, priority level, and task dependencies.
"""


# ── Start the server ────────────────────────────────────────
if __name__ == "__main__":
    print("Starting Todo Manager MCP Server...")
    print("   Connect your AI client to this server!")
    print("   Tools:     add_task, complete_task, delete_task, search_tasks")
    print("   Resources: todo://tasks, todo://pending")
    print("   Prompts:   daily_summary, prioritize")
    mcp.run()
