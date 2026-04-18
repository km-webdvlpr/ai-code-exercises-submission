# Algorithm Deconstruction Challenge

## Selected Algorithm

I chose the **Task Priority Sorting Algorithm** in the Python version because it was the shortest and clearest one to understand quickly.

Files I used:
- `task_priority.py`
- `models.py`
- `tests/test_task_priority.py`

## Why I Chose This Algorithm

I chose this algorithm because it is focused on one clear job: ranking tasks by importance. Compared with the text parser and merge algorithm, this one has fewer moving parts and was easier for me to trace step by step.

## What The Algorithm Does

My understanding is that this algorithm gives each task a score and then sorts tasks from highest score to lowest score.

It does that in three stages:

1. `calculate_task_score(task)` works out one numeric score for a single task.
2. `sort_tasks_by_importance(tasks)` calculates a score for every task and sorts the full list.
3. `get_top_priority_tasks(tasks, limit=5)` returns only the first few highest-ranked tasks.

## What I Confirmed From The Code

These points are confirmed from the code:

- The main scoring function is `calculate_task_score(task)` in `task_priority.py`.
- The sorting function is `sort_tasks_by_importance(tasks)` in `task_priority.py`.
- The top-N helper is `get_top_priority_tasks(tasks, limit=5)` in `task_priority.py`.
- The algorithm reads these task fields: `priority`, `due_date`, `status`, `tags`, and `updated_at`.
- The `Task` model defines those fields in `models.py`.
- The task status values include `TODO`, `IN_PROGRESS`, `REVIEW`, and `DONE`.
- The task priority values include `LOW`, `MEDIUM`, `HIGH`, and `URGENT`.
- The tests in `tests/test_task_priority.py` confirm the expected behavior for priority, due date, status, tags, recency, sorting, and top-N selection.

## What I Inferred

These points are my interpretation, not directly stated in comments:

- The score is a business-rule score, not an objective truth about importance.
- The algorithm is trying to balance urgency and importance instead of using only one factor.
- The recent update bonus probably exists to keep active work visible.
- The large penalty for `DONE` is meant to push finished work toward the bottom of the list.

## Step-By-Step Breakdown

### 1. Start with a base score from priority

The function first looks at task priority and converts it into a starting score.

- `LOW` gets weight `1`
- `MEDIUM` gets weight `2`
- `HIGH` gets weight `4`
- `URGENT` gets weight `6`

That weight is multiplied by `10`.

So the starting scores are:

- `LOW` -> `10`
- `MEDIUM` -> `20`
- `HIGH` -> `40`
- `URGENT` -> `60`

### 2. Increase the score if the due date is close

If the task has a due date, the algorithm checks how many days are left until it is due.

- overdue -> `+35`
- due today -> `+20`
- due in 2 days or less -> `+15`
- due within 7 days -> `+10`

This means a lower-priority task can still move up the list if it is due very soon.

### 3. Decrease the score for less active statuses

The algorithm reduces the score for some statuses:

- `DONE` -> `-50`
- `REVIEW` -> `-15`

There is no extra penalty or bonus for `TODO` or `IN_PROGRESS`.

### 4. Increase the score for important tags

If the task has any of these tags, it gets `+8`:

- `blocker`
- `critical`
- `urgent`

This means the algorithm treats some tags as signals that the task matters more.

### 5. Increase the score for recent activity

If the task was updated less than one day ago, it gets `+5`.

This gives a small boost to tasks that are currently active.

### 6. Return the final score

After all additions and deductions, the function returns one final number.

## How Sorting Works

After each task gets a score, `sort_tasks_by_importance(tasks)` does this:

1. Builds a list of `(score, task)` pairs.
2. Sorts that list by score in descending order.
3. Extracts only the tasks from the sorted pairs.

So the main idea is:

`task -> score -> sorted by score -> ranked task list`

## Simple Data Flow

```text
Task object
  -> calculate_task_score(task)
  -> numeric score
  -> pair score with task
  -> sort all pairs highest to lowest
  -> return ordered task list
  -> optionally slice first N tasks
```

## Worked Example

If I imagine a task with:

- priority = `HIGH`
- due tomorrow
- status = `TODO`
- tags = `["project", "critical"]`
- updated today

Then the score would be:

- base from `HIGH` = `40`
- due soon bonus = `15`
- status change = `0`
- `critical` tag bonus = `8`
- updated recently bonus = `5`

Final score = `68`

That helped me see that the algorithm is not just sorting by priority label. It combines several signals into one number.

## Why The Order Can Be Surprising

One useful thing I noticed is that a `LOW` priority task can still rank above a `HIGH` priority task if it is overdue or has strong urgency signals.

For example:

- a `LOW` task that is overdue starts at `10` and then gets `+35`
- a `HIGH` task with no due date starts at `40`

That means the gap becomes much smaller, and extra tag or recency bonuses can change the order again.

## How The Tests Helped My Understanding

The tests made the intent much clearer for me.

From `tests/test_task_priority.py`, I confirmed that:

- higher priorities should score higher than lower priorities
- overdue tasks should rank above tasks due today
- review and done tasks should rank lower
- `critical`, `urgent`, and `blocker` tags should raise the score
- recently updated tasks should rank higher than older ones
- the algorithm should return tasks in descending importance order
- `get_top_priority_tasks()` should return only the requested number of items

I also ran the priority algorithm tests and they all passed.

## What Was Still Slightly Hard To Understand At First

The part that took me the longest to understand was that the algorithm is not sorting directly by task fields. It converts everything into one score first, and only then sorts.

At first I also expected `HIGH` to mean a simple fixed order, but the due date, tags, and status can change that order a lot.

## Reflection Questions

### How did the AI explanation change my understanding of the algorithm?

It helped me move from "this is a sorting function" to "this is a weighted scoring system followed by sorting." That was the biggest shift in my understanding.

### What aspects were still difficult to understand after AI explanation?

The main difficulty was judging the effect of each rule when several rules apply at once. The worked example helped with that.

### How would I explain this algorithm to another junior developer?

I would say: this algorithm gives every task a score based on priority, urgency, status, tags, and recent activity. After that, it sorts tasks by score so the most important-looking tasks appear first.

### Did I test this understanding against AI?

Yes. I checked my understanding against the actual code structure and the unit tests. That helped me see whether my explanation matched the real behavior.

### How might I improve the algorithm based on my understanding?

I would not rewrite it for this exercise, but I can see some possible improvements:

- make the score weights configurable instead of hard-coded
- document why `HIGH` and `URGENT` use larger jumps than the enum values in `models.py`
- avoid calling `datetime.now()` twice inside the same scoring run
- explain the business reason for the `+5` recent-update bonus

## My Final Explanation

My final understanding is that this algorithm is a rule-based prioritization system. It does not just ask "what is the task priority?" It asks a bigger question: "given priority, due date, status, tags, and recent activity, which task should appear first right now?"

That is why the algorithm first calculates a score and then sorts tasks by that score. Once I saw it that way, the whole file became much easier to understand.
