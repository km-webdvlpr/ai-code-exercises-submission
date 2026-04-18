import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

from models import TaskPriority
from task_parser import get_next_weekday, parse_task_from_text


class TaskParserTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2024, 1, 15, 9, 0, 0)

    def test_parse_basic_task_keeps_plain_title(self):
        task = parse_task_from_text("Buy milk")

        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.priority, TaskPriority.MEDIUM)
        self.assertEqual(task.tags, [])
        self.assertIsNone(task.due_date)

    @patch("task_parser.datetime")
    def test_parse_task_with_priority_tag_and_due_date(self, mock_datetime):
        mock_datetime.now.return_value = self.now

        task = parse_task_from_text("Buy milk @shopping !urgent #tomorrow")

        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.priority, TaskPriority.URGENT)
        self.assertEqual(task.tags, ["shopping"])
        self.assertEqual(
            task.due_date,
            self.now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1),
        )

    def test_parse_task_with_embedded_markers_cleans_title(self):
        task = parse_task_from_text("Finish report @work and slides !high")

        self.assertEqual(task.title, "Finish report and slides")
        self.assertEqual(task.priority, TaskPriority.HIGH)
        self.assertEqual(task.tags, ["work"])

    def test_get_next_weekday_moves_to_next_occurrence(self):
        monday = datetime(2024, 1, 15, 0, 0, 0)
        next_friday = get_next_weekday(monday, 4)

        self.assertEqual(next_friday, monday + timedelta(days=4))


if __name__ == "__main__":
    unittest.main()
