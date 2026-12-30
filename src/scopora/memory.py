"""Tiny in-memory session memory. Swap for a persistent backend later."""

from __future__ import annotations


class Memory:
    def __init__(self) -> None:
        self._items: list[str] = []

    def add(self, item: str) -> None:
        self._items.append(item)

    def all(self) -> list[str]:
        return list(self._items)
