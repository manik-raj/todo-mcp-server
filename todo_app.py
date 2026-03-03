"""
todo_app.py — Core Todo List Application (Standalone)
======================================================
This is a simple todo list manager that stores tasks in a JSON file.
It works completely on its own — no MCP needed.

Later, we'll wrap this with an MCP server so any AI can use it.
"""

import json
import os
from datetime import datetime

# Where tasks are stored
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def _load_tasks() -> list[dict]:
    """Load tasks from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def _save_tasks(tasks: list[dict]) -> None:
    """Save tasks to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title: str, priority: str = "medium") -> dict:
    """
    Add a new task.
    
    Args:
        title: What the task is about
        priority: "low", "medium", or "high"
    
    Returns:
        The newly created task
    """
    tasks = _load_tasks()

    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().isoformat(),
    }

    tasks.append(new_task)
    _save_tasks(tasks)
    return new_task


def complete_task(task_id: int) -> dict | None:
    """
    Mark a task as done.
    
    Returns:
        The updated task, or None if not found
    """
    tasks = _load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            _save_tasks(tasks)
            return task

    return None


def delete_task(task_id: int) -> bool:
    """
    Delete a task by its ID.
    
    Returns:
        True if deleted, False if not found
    """
    tasks = _load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) < original_count:
        _save_tasks(tasks)
        return True
    return False


def get_all_tasks() -> list[dict]:
    """Get every task (done and not done)."""
    return _load_tasks()


def get_pending_tasks() -> list[dict]:
    """Get only tasks that are NOT done yet."""
    return [t for t in _load_tasks() if not t["done"]]


def search_tasks(query: str) -> list[dict]:
    """
    Search tasks by title (case-insensitive).
    
    Args:
        query: Text to search for in task titles
    """
    query_lower = query.lower()
    return [t for t in _load_tasks() if query_lower in t["title"].lower()]


# ── Quick test ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🗂️  Todo App — Quick Test")
    print("=" * 40)

    # Add some tasks
    t1 = add_task("Buy groceries", "high")
    t2 = add_task("Read about MCP servers", "medium")
    t3 = add_task("Clean desk", "low")
    print(f"✅ Added 3 tasks")

    # Complete one
    complete_task(t1["id"])
    print(f"✅ Completed: {t1['title']}")

    # Show pending
    pending = get_pending_tasks()
    print(f"\n📋 Pending tasks ({len(pending)}):")
    for t in pending:
        print(f"   [{t['priority'].upper()}] {t['title']}")

    # Search
    results = search_tasks("MCP")
    print(f"\n🔍 Search 'MCP': Found {len(results)} task(s)")

    # Cleanup test data
    os.remove(DATA_FILE)
    print("\n🧹 Cleaned up test data")
