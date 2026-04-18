# Knowing Where to Start

## Exercise Context

I used the Python version of the starter code because it is the quickest to read.

Confirmed from the repository root `README.md`:
- the exercise **"Knowing Where to Start"** points to the same starter code used for `code-algorithms`
- that means this exercise is based on the algorithm-focused Task Manager project

Project path I used:
- `use-cases/code-algorithms/python/TaskManager`

## My Goal

For this exercise, my goal was not to understand every file at once.

My goal was to answer this simpler question first:

**If I open this codebase for the first time, where should I start reading so I can understand it quickly without getting lost?**

## My Short Answer

If I were dropped into this codebase with no context, I would start in this order:

1. `models.py`
2. the matching test file for the feature I care about
3. the main algorithm file for that feature
4. `task_manager.py`
5. `cli.py` only if I need to see how users trigger the code

That order works because:

- `models.py` tells me what the important objects look like
- tests tell me what behavior is expected
- the algorithm file shows how that behavior is implemented
- `task_manager.py` shows how the pieces fit into the app
- `cli.py` is mostly user input and command wiring

## The Project Structure I Used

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
    |-- test_task_manager.py
    |-- test_task_priority.py
    |-- test_task_parser.py
    `-- test_task_list_merge.py
```

## What Each Main File Seems To Do

### `models.py`

This is the best first file because it defines the shared data model:

- `TaskPriority`
- `TaskStatus`
- `Task`

Confirmed from the code:
- a `Task` has fields like `title`, `description`, `priority`, `status`, `due_date`, `updated_at`, and `tags`

That immediately helps me understand what the rest of the code is working with.

### `task_priority.py`

This file handles ranking tasks by importance.

Main functions:
- `calculate_task_score(task)`
- `sort_tasks_by_importance(tasks)`
- `get_top_priority_tasks(tasks, limit=5)`

This is the smallest and easiest algorithm file to understand first.

### `task_parser.py`

This file turns free-form text into a structured `Task`.

Main functions:
- `parse_task_from_text(text)`
- `get_next_weekday(current_date, weekday)`

It is helpful if I want to understand how text markers like `@tag`, `!priority`, and `#date` are interpreted.

### `task_list_merge.py`

This file handles merging tasks from two sources.

Main functions:
- `merge_task_lists(local_tasks, remote_tasks)`
- `resolve_task_conflict(local_task, remote_task)`

This looks like the most complex algorithm file because it has conflict resolution rules and multiple outputs.

### `task_manager.py`

This is the application service layer.

It brings together storage and task operations like:
- create
- list
- update status
- update priority
- update due date
- tagging
- statistics

If I want to understand how the algorithms connect to the wider app, this is the next file I would read after the algorithm file.

### `cli.py`

This is the command-line interface.

It is useful when I want to understand:
- what commands the user can run
- which `TaskManager` methods are called

I would not start here unless I specifically care about user commands.

### `storage.py`

This file is about saving and loading tasks as JSON.

It matters if I want to trace persistence, but it is not my first stop for algorithm understanding.

## My Best Starting Point By Question

### If I want to understand task ranking

I would start with:

1. `tests/test_task_priority.py`
2. `task_priority.py`
3. `models.py`

Why:
- the tests show what "correct ranking" means
- the algorithm file shows how the score is calculated
- the model file explains the task fields used during scoring

### If I want to understand text parsing

I would start with:

1. `tests/test_task_parser.py`
2. `task_parser.py`
3. `models.py`

Why:
- the tests give example inputs and expected parsed outputs
- the parser file shows how the regex and date logic work
- the model file shows what the parser is creating

### If I want to understand syncing or merging

I would start with:

1. `tests/test_task_list_merge.py`
2. `task_list_merge.py`
3. `models.py`

Why:
- merge logic is harder to understand from code alone
- the tests explain important cases like local-only, remote-only, and conflict resolution
- the model file explains the task fields involved in conflict decisions

### If I want to understand the full app flow

I would start with:

1. `cli.py`
2. `task_manager.py`
3. `storage.py`
4. `models.py`

Why:
- that order follows the path from user command to application logic to persistence

## Why I Would Often Start With Tests

Before doing this exercise, I might have started with the biggest file or the main CLI.

Now I would usually start with tests when they exist, because they answer three useful questions fast:

1. What does this code claim to do?
2. What inputs matter?
3. What outputs or behaviors are considered correct?

In this codebase, the test file names match the feature files very clearly:

- `test_task_priority.py` -> `task_priority.py`
- `test_task_parser.py` -> `task_parser.py`
- `test_task_list_merge.py` -> `task_list_merge.py`

That makes the project easier to navigate.

## My Actual Reading Strategy

If I had only 15 minutes, this is how I would approach the project:

1. Open `models.py` to learn the shape of a `Task`
2. Pick one feature question
3. Open the matching test file to see expected behavior
4. Open the matching implementation file
5. Only then open `task_manager.py` if I need application context

This keeps me from trying to understand everything at once.

## What I Confirmed From The Code

These are confirmed:

- the Python project is small and flat, which makes it good for quick orientation
- the three algorithm-focused files are `task_priority.py`, `task_parser.py`, and `task_list_merge.py`
- the model definitions live in `models.py`
- the app-level orchestration lives in `task_manager.py`
- the command entry point is `cli.py`
- there are dedicated test files for each algorithm
- running `python -m unittest discover tests -v` passes all 55 tests

## What I Inferred

These are my own conclusions rather than something the code states directly:

- this project is designed to teach focused code reading, because the files are separated by concern
- `task_priority.py` is the easiest place to start
- `task_list_merge.py` is the hardest place to start if I have no context
- tests are probably the fastest way for a junior developer to build confidence in this codebase

## Where I Would Start First

If I had to choose only one file to start with for this exercise, I would choose `models.py`.

Reason:

Once I understand the `Task` object and its fields, the rest of the project becomes much easier to read. After that, I would go to the test file that matches the feature I care about.

## What I Would Open Next If I Got Stuck

If I got stuck while reading an algorithm file, I would open:

- `models.py` to understand the data being used
- the matching test file to see examples
- `task_manager.py` to understand how the algorithm is used in the app

That gives me a simple fallback path instead of guessing.

## Reflection

This exercise helped me realize that "where to start" is not random. A better starting point depends on what question I am trying to answer.

My biggest takeaway is:

**I do not need to read the whole codebase in order. I need to find the smallest useful entry point.**

For this project, the smallest useful entry point is usually:

`models.py` + matching test file + matching feature file

That is the approach I would use again in a new codebase.
