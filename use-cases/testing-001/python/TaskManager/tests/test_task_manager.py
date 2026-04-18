import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock

from models import Task, TaskPriority, TaskStatus
from task_manager import TaskManager


class TaskManagerTests(unittest.TestCase):
    def test_create_task_returns_none_for_invalid_date(self):
        manager = TaskManager()
        manager.storage = Mock()

        task_id = manager.create_task("Bad date", due_date_str="2024/01/15")

        self.assertIsNone(task_id)
        manager.storage.add_task.assert_not_called()

    def test_update_task_status_done_marks_task_and_saves(self):
        task = Task("Finish work", priority=TaskPriority.HIGH)
        manager = TaskManager()
        manager.storage = Mock()
        manager.storage.get_task.return_value = task

        result = manager.update_task_status(task.id, TaskStatus.DONE.value)

        self.assertTrue(result)
        self.assertEqual(task.status, TaskStatus.DONE)
        manager.storage.save.assert_called_once()

    def test_add_tag_to_task_avoids_duplicate_tags(self):
        task = Task("Tagged task", tags=["work"])
        manager = TaskManager()
        manager.storage = Mock()
        manager.storage.get_task.return_value = task

        first_result = manager.add_tag_to_task(task.id, "work")
        second_result = manager.add_tag_to_task(task.id, "urgent")

        self.assertTrue(first_result)
        self.assertTrue(second_result)
        self.assertEqual(task.tags, ["work", "urgent"])

    def test_get_statistics_counts_status_priority_and_recent_completions(self):
        now = datetime.now()
        todo_task = Task("Todo", priority=TaskPriority.LOW)

        done_task = Task("Done", priority=TaskPriority.HIGH)
        done_task.status = TaskStatus.DONE
        done_task.completed_at = now - timedelta(days=2)

        manager = TaskManager()
        manager.storage = Mock()
        manager.storage.get_all_tasks.return_value = [todo_task, done_task]

        stats = manager.get_statistics()

        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["by_status"]["todo"], 1)
        self.assertEqual(stats["by_status"]["done"], 1)
        self.assertEqual(stats["by_priority"]["LOW"], 1)
        self.assertEqual(stats["by_priority"]["HIGH"], 1)
        self.assertEqual(stats["completed_last_week"], 1)


if __name__ == "__main__":
    unittest.main()
