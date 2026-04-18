# Testing Exercise Journal

## What I Worked On

I completed the Python testing exercise by adding a focused `tests/` suite for the Task Manager project.

## Why I Chose Python

I chose Python because the codebase is small, the modules are clearly separated, and it was the fastest version for me to add meaningful tests to.

## Areas I Covered

I added tests for:

- task prioritization
- task parsing
- task list merging
- task manager behavior

## Why I Picked Those Areas

I wanted to cover both:

- core application behavior
- logic-heavy algorithm behavior

That gave me a better balance than only testing the CLI or only testing one helper function.

## Tests I Added

### `tests/test_task_priority.py`

Covers:
- due-date impact on score
- done-task penalty
- task sorting order
- top-N selection

### `tests/test_task_parser.py`

Covers:
- plain text parsing
- parsing tags, priority, and due dates
- cleaning marker text from titles
- next-weekday helper logic

### `tests/test_task_list_merge.py`

Covers:
- local-only tasks
- newer remote updates
- completion status winning during conflict resolution

### `tests/test_task_manager.py`

Covers:
- invalid date handling
- marking a task as done
- duplicate tag avoidance
- statistics calculation

## Verification

I ran:

```bash
python -m unittest discover tests -v
```

Confirmed result:
- all 15 tests passed

## What I Learned

The biggest lesson for me was that a small, targeted test suite can still give strong confidence if I choose the right behaviors to test.

I did not need to test every single line. I needed to test the areas where:
- logic branches
- data transformations happen
- edge cases are likely

## Final Summary

I completed the testing exercise by creating a practical Python test suite that covers the key behavior of the Task Manager project. The new suite gives me a much clearer safety net than the original starter code had.
