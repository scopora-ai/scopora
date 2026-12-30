"""Tool registry with a permission gate before execution."""

from __future__ import annotations

from typing import Callable


class Toolkit:
    def __init__(self) -> None:
        self._tools: dict[str, Callable] = {}

    def register(self, name: str, fn: Callable) -> None:
        self._tools[name] = fn

    def names(self) -> list[str]:
        return sorted(self._tools)

    def call(self, name: str, *args, approved: bool = False, **kwargs):
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")
        if not approved:
            raise PermissionError(f"Tool '{name}' needs approval before it runs.")
        return self._tools[name](*args, **kwargs)
