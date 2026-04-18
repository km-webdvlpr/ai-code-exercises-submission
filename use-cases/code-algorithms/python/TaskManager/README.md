# Task Manager

## Project Overview

This project is a small command-line Task Manager written in Python. It supports the main task workflow and also includes algorithm-focused modules for prioritization, parsing task text, and merging task lists.

## Main Features

- Create tasks with titles, descriptions, due dates, priorities, and tags
- List tasks with optional filters
- Update task status, priority, and due date
- Add or remove tags
- View task details and statistics
- Rank tasks by importance
- Parse free-form text into structured tasks
- Merge task lists from two sources

## Project Structure

```text
TaskManager/
|-- cli.py
|-- models.py
|-- storage.py
|-- task_manager.py
|-- task_priority.py
|-- task_parser.py
|-- task_list_merge.py
`-- tests/
```

## File Guide

### `cli.py`

The command-line interface. This is the place to start if I want to see what commands the user can run.

### `task_manager.py`

The main service layer. This file coordinates task creation, updates, and reporting.

### `models.py`

Defines the `Task` model plus the priority and status enums.

### `storage.py`

Handles JSON persistence for tasks.

### `task_priority.py`

Contains the algorithm for scoring and sorting tasks by importance.

### `task_parser.py`

Converts free-form text like `Buy milk @shopping !urgent #tomorrow` into a structured task.

### `task_list_merge.py`

Merges two task collections and resolves conflicts.

## Requirements

- Python 3.11 or higher
- No extra runtime dependencies for the main Task Manager project

## Installation

```bash
git clone <repository-url>
cd TaskManager
```

## Running The CLI

### Create a task

```bash
python cli.py create "Finish assignment" --description "Submit before class" --priority 3 --due "2026-04-25" --tags "school,urgent"
```

### List tasks

```bash
python cli.py list
python cli.py list --status todo
python cli.py list --priority 4
python cli.py list --overdue
```

### Update a task

```bash
python cli.py status <task_id> in_progress
python cli.py priority <task_id> 4
python cli.py due <task_id> "2026-04-30"
```

### Manage tags

```bash
python cli.py tag <task_id> school
python cli.py untag <task_id> school
```

### Inspect and analyze

```bash
python cli.py show <task_id>
python cli.py stats
```

## Running Tests

```bash
python -m unittest discover tests -v
```

## Example Workflow

1. Create a task from the CLI
2. The CLI calls `TaskManager`
3. A `Task` object is created in `models.py`
4. `storage.py` saves it to `tasks.json`
5. The CLI prints the result back to me

## Troubleshooting

### Invalid date format

Dates should use this format:

```text
YYYY-MM-DD
```

### No tasks found

If filters are too narrow, the list command may return no tasks.

### Missing `tasks.json`

That file is created automatically when tasks are saved for the first time.

## Best Starting Points For Reading The Code

- Start with `models.py` if I want to understand the data
- Start with `task_manager.py` if I want to understand the app behavior
- Start with `task_priority.py` if I want to understand algorithmic ranking
- Start with `tests/` if I want to understand expected behavior quickly

## Final Note

This codebase is small enough to learn quickly if I read it feature by feature instead of trying to understand everything at once.
