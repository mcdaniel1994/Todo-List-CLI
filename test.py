import os
import unittest

import app


class TodoTests(unittest.TestCase):
    def setUp(self):
        # Use a temp CSV so tests never touch real data, and start clean.
        self.original_filename = app.FILENAME
        app.FILENAME = "test_todos.csv"
        app.todos.clear()

    def tearDown(self):
        app.todos.clear()
        if os.path.exists(app.FILENAME):
            os.remove(app.FILENAME)
        app.FILENAME = self.original_filename

    def test_add_one_task_appends(self):
        self.assertTrue(app.add_one_task("Buy milk"))
        self.assertEqual(app.todos, ["Buy milk"])

    def test_add_one_task_strips_title(self):
        app.add_one_task("  Walk dog  ")
        self.assertEqual(app.todos, ["Walk dog"])

    def test_add_one_task_rejects_empty(self):
        self.assertFalse(app.add_one_task("   "))
        self.assertFalse(app.add_one_task(""))
        self.assertEqual(app.todos, [])

    def test_delete_task_removes_correct_item(self):
        app.add_one_task("First")
        app.add_one_task("Second")
        app.add_one_task("Third")
        self.assertTrue(app.delete_task(2))
        self.assertEqual(app.todos, ["First", "Third"])

    def test_delete_task_out_of_range(self):
        app.add_one_task("Only")
        self.assertFalse(app.delete_task(0))
        self.assertFalse(app.delete_task(5))
        self.assertEqual(app.todos, ["Only"])

    def test_save_and_load_round_trip(self):
        app.add_one_task("Task A")
        app.add_one_task("Task B, with comma")
        app.save_todos()
        app.todos.clear()
        app.load_todos()
        self.assertEqual(app.todos, ["Task A", "Task B, with comma"])

    def test_load_missing_file_starts_empty(self):
        if os.path.exists(app.FILENAME):
            os.remove(app.FILENAME)
        app.load_todos()
        self.assertEqual(app.todos, [])

    def test_print_list_runs_empty_and_non_empty(self):
        # Should not raise in either state.
        app.print_list()
        app.add_one_task("Something")
        app.print_list()


if __name__ == "__main__":
    unittest.main()
