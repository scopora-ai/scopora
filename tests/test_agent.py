import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from scopora import Agent, Toolkit


class TestAgent(unittest.TestCase):
    def test_plan_has_steps(self):
        self.assertGreaterEqual(len(Agent().plan("do a thing")), 3)

    def test_run_plan_completes(self):
        steps = Agent().run_plan("do a thing")
        self.assertTrue(all(s.status == "done" for s in steps))

    def test_tool_needs_approval(self):
        tk = Toolkit()
        tk.register("echo", lambda x: x)
        with self.assertRaises(PermissionError):
            tk.call("echo", "hi")
        self.assertEqual(tk.call("echo", "hi", approved=True), "hi")


if __name__ == "__main__":
    unittest.main()
