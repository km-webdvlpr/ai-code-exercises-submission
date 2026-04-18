import unittest
from datetime import datetime, timedelta

from models import Task, TaskPriority, TaskStatus
from task_list_merge import merge_task_lists, resolve_task_conflict


class TaskListMergeTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2024, 1, 15, 12, 0, 0)

    def test_merge_task_lists_marks_local_only_task_for_remote_create(self):
        local_task = Task("Local task", priority=TaskPriority.MEDIUM)
        local_task.id = "task-1"
        local_task.updated_at = self.now

        merged, to_create_remote, to_update_remote, to_create_local, to_update_local = merge_task_lists(
            {"task-1": local_task},
            {},
        )

        self.assertIn("task-1", merged)
        self.assertIn("task-1", to_create_remote)
        self.assertEqual(to_update_remote, {})
        self.assertEqual(to_create_local, {})
        self.assertEqual(to_update_local, {})

    def test_resolve_task_conflict_prefers_newer_non_status_fields(self):
        local_task = Task("Local title", "Local description", TaskPriority.MEDIUM)
        remote_task = Task("Remote title", "Remote description", TaskPriority.HIGH)
        local_task.updated_at = self.now
        remote_task.updated_at = self.now + timedelta(hours=1)
        local_task.tags = ["local"]
        remote_task.tags = ["remote"]

        merged_task, update_local, update_remote = resolve_task_conflict(local_task, remote_task)

        self.assertEqual(merged_task.title, "Remote title")
        self.assertEqual(merged_task.description, "Remote description")
        self.assertEqual(merged_task.priority, TaskPriority.HIGH)
        self.assertTrue(update_local)
        self.assertTrue(update_remote)

    def test_resolve_task_conflict_done_status_wins(self):
        local_task = Task("Task", priority=TaskPriority.MEDIUM)
        remote_task = Task("Task", priority=TaskPriority.MEDIUM)
        local_task.updated_at = self.now
        remote_task.updated_at = self.now + timedelta(hours=1)
        remote_task.status = TaskStatus.DONE
        remote_task.completed_at = self.now + timedelta(hours=1)

        merged_task, update_local, _ = resolve_task_conflict(local_task, remote_task)

        self.assertEqual(merged_task.status, TaskStatus.DONE)
        self.assertEqual(merged_task.completed_at, remote_task.completed_at)
        self.assertTrue(update_local)


if __name__ == "__main__":
    unittest.main()
