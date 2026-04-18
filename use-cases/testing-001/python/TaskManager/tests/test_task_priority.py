import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

from models import Task, TaskPriority, TaskStatus
from task_priority import (
    calculate_task_score,
    get_top_priority_tasks,
    sort_tasks_by_importance,
)


class TaskPriorityTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2024, 1, 15, 12, 0, 0)

    @patch("task_priority.datetime")
    def test_due_soon_task_scores_higher_than_task_without_due_date(self, mock_datetime):
        mock_datetime.now.return_value = self.now

        due_soon = Task("Due soon", priority=TaskPriority.MEDIUM)
        due_soon.due_date = self.now + timedelta(days=1)
        due_soon.updated_at = self.now - timedelta(days=2)

        no_due_date = Task("No due date", priority=TaskPriority.MEDIUM)
        no_due_date.updated_at = self.now - timedelta(days=2)

        self.assertGreater(
            calculate_task_score(due_soon),
            calculate_task_score(no_due_date),
        )

    @patch("task_priority.datetime")
    def test_done_task_scores_lower_than_active_task(self, mock_datetime):
        mock_datetime.now.return_value = self.now

        active_task = Task("Active", priority=TaskPriority.HIGH)
        active_task.updated_at = self.now

        done_task = Task("Done", priority=TaskPriority.HIGH)
        done_task.status = TaskStatus.DONE
        done_task.updated_at = self.now

        self.assertGreater(
            calculate_task_score(active_task),
            calculate_task_score(done_task),
        )

    def test_sort_tasks_by_importance_orders_highest_score_first(self):
        urgent = Task("Urgent", priority=TaskPriority.URGENT)
        urgent.updated_at = datetime.now() - timedelta(days=2)

        due_soon = Task("Due soon", priority=TaskPriority.MEDIUM)
        due_soon.due_date = datetime.now() + timedelta(days=1)
        due_soon.updated_at = datetime.now() - timedelta(days=2)

        done = Task("Done", priority=TaskPriority.HIGH)
        done.status = TaskStatus.DONE
        done.updated_at = datetime.now() - timedelta(days=2)

        ordered = sort_tasks_by_importance([done, due_soon, urgent])

        self.assertEqual(ordered[0].title, "Urgent")
        self.assertEqual(ordered[-1].title, "Done")

    def test_get_top_priority_tasks_respects_limit(self):
        tasks = [
            Task("Task 1", priority=TaskPriority.LOW),
            Task("Task 2", priority=TaskPriority.MEDIUM),
            Task("Task 3", priority=TaskPriority.HIGH),
            Task("Task 4", priority=TaskPriority.URGENT),
        ]

        top_tasks = get_top_priority_tasks(tasks, limit=2)

        self.assertEqual(len(top_tasks), 2)
        self.assertEqual(top_tasks[0].title, "Task 4")


if __name__ == "__main__":
    unittest.main()
