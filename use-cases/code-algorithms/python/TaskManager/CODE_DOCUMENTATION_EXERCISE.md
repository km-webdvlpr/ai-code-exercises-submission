# Code Documentation Exercise

This write-up documents the same merge functions that I also documented more clearly in the source docstrings in `task_list_merge.py`.

## Function I Documented

I chose to document the merge logic in:
- `merge_task_lists(local_tasks, remote_tasks)`
- `resolve_task_conflict(local_task, remote_task)`

I chose these because they were the most logic-heavy functions in the Python Task Manager algorithms.

## High-Level Intent

My understanding is that these functions solve a synchronization problem:

- two task stores exist
- some tasks only exist in one store
- some tasks exist in both stores but may differ
- the code needs to produce one merged view and also say which side needs to be updated

## Comprehensive Function Documentation

### `merge_task_lists(local_tasks, remote_tasks)`

**Purpose**

Merge two dictionaries of tasks and categorize what needs to be created or updated in each source.

**Parameters**

- `local_tasks`: dictionary in the form `{task_id: task}`
- `remote_tasks`: dictionary in the form `{task_id: task}`

**Returns**

A tuple with five values:

1. `merged_tasks`
2. `to_create_remote`
3. `to_update_remote`
4. `to_create_local`
5. `to_update_local`

**What it does**

1. Collects all task ids from both sources
2. Checks each id one by one
3. If the task exists only locally, it should be created remotely
4. If the task exists only remotely, it should be created locally
5. If the task exists in both places, it delegates conflict handling to `resolve_task_conflict`

**Important behavior**

- It does not directly decide all conflict rules itself
- It uses `resolve_task_conflict` for tasks that exist in both places
- It returns both the merged view and the sync actions

**Edge cases**

- one side may be empty
- the same task may have different timestamps, statuses, or tags
- a completed task may need special handling

### `resolve_task_conflict(local_task, remote_task)`

**Purpose**

Resolve differences between two versions of the same task.

**Parameters**

- `local_task`: the local version of a task
- `remote_task`: the remote version of the same task

**Returns**

A tuple with:

1. `merged_task`
2. `should_update_local`
3. `should_update_remote`

**Main rules**

1. Start with a deep copy of the local task
2. For title, description, priority, and due date:
   the most recently updated version wins
3. For completion:
   `DONE` wins over a non-completed state
4. For other differing non-completed statuses:
   the most recently updated version wins
5. For tags:
   merge both tag lists using a union
6. Set the merged task timestamp to the latest timestamp

**Why the function matters**

This function contains the actual sync policy. It decides not just what the merged task should look like, but also which side needs to be updated afterward.

## Step-By-Step Logic Explanation

```text
Get all ids from both sources
  -> if id only in local: keep local, create in remote
  -> if id only in remote: keep remote, create in local
  -> if id in both:
       compare timestamps
       apply special DONE rule
       merge tags
       choose latest updated_at
       mark which side needs syncing
```

## Assumptions I Noticed

- `updated_at` is trusted as the main freshness signal
- completion is treated as more important than most other status differences
- tags should never be lost, so they are merged instead of choosing one side

## Example Usage

```python
merged, to_create_remote, to_update_remote, to_create_local, to_update_local = merge_task_lists(
    local_tasks,
    remote_tasks
)
```

## Notes For Another Developer

- If I want to change sync policy, `resolve_task_conflict()` is the main place to edit
- If I want to track deletes, this code would need extra rules because it currently assumes missing means create on the other side
- If I want deterministic tag order, I would need to sort the merged tags after the set union

## Final Summary

My final understanding is that `merge_task_lists()` is the orchestration function, while `resolve_task_conflict()` is the policy function. The first one organizes the sync process, and the second one decides how conflicting task data should be combined.
