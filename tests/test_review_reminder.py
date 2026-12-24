import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import review_reminder as rr


class TestReviewReminder(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        rr.DATA_FILE = Path(self.tmp.name) / "reviews.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_schedules_2_7_30(self):
        rr.add("ROS 2 topics")
        items = rr.load()
        self.assertEqual(len(items), 1)
        today = date.today()
        expected = [(today + timedelta(days=d)).isoformat() for d in (2, 7, 30)]
        self.assertEqual(items[0]["reviews"], expected)

    def test_done_marks_earliest_pending(self):
        rr.add("demo")
        rr.done(1)
        item = rr.load()[0]
        self.assertEqual(item["done"], [item["reviews"][0]])

    def test_load_empty(self):
        self.assertEqual(rr.load(), [])


if __name__ == "__main__":
    unittest.main()
