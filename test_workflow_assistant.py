import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import workflow_assistant as m
class WorkflowTests(unittest.TestCase):
    def test_the_plan_creates_then_assigns(self):
        result = m.plan({"email": "a@b.co", "need": "New booking site", "owner": "ada"})
        self.assertEqual(result["actions"][0]["op"], "create")
        self.assertEqual(result["actions"][1]["record"]["owner"], "ada")
        self.assertEqual(result["actions"][1]["record"]["title"], "New booking site")

    def test_a_missing_need_is_rejected(self):
        with self.assertRaises(ValueError):
            m.plan({"email": "a@b.co", "need": ""})
