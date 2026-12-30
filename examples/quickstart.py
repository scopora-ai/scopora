"""Run: python examples/quickstart.py"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from scopora import Agent, Toolkit


def main() -> None:
    agent = Agent(name="Friday", toolkit=Toolkit())
    for step in agent.run_plan("Research a topic and write a summary"):
        print(f"[{step.status}] {step.title}")


if __name__ == "__main__":
    main()
