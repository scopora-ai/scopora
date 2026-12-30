"""Core agent: task planning plus a minimal reasoning-acting loop."""

from __future__ import annotations

from dataclasses import dataclass, field

from .memory import Memory
from .toolkit import Toolkit


@dataclass
class TaskStep:
    title: str
    status: str = "pending"  # pending | running | done


@dataclass
class Agent:
    name: str = "Friday"
    system_prompt: str = "You're a helpful assistant."
    toolkit: Toolkit = field(default_factory=Toolkit)
    memory: Memory = field(default_factory=Memory)

    def plan(self, goal: str) -> list[TaskStep]:
        """Break a goal into a tracked plan. Replace with model-driven planning."""
        return [
            TaskStep(f"Understand the goal: {goal}"),
            TaskStep("Gather the needed information"),
            TaskStep("Execute with tools"),
            TaskStep("Verify the result"),
            TaskStep("Report back"),
        ]

    def run_plan(self, goal: str) -> list[TaskStep]:
        steps = self.plan(goal)
        for step in steps:
            step.status = "running"
            self.memory.add(f"[{self.name}] {step.title}")
            step.status = "done"
        return steps
