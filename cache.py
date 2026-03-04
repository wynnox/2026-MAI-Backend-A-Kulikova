from dataclasses import dataclass
from typing import Optional, Dict

@dataclass
class Node:
    key: str
    value: str
    prev: Optional["Node"] = None
    next: Optional["Node"] = None

class LRUCache:
    def __init__(self, capacity: int=10) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")

        self.capacity = capacity
        self._map: Dict[str, Node] = {}

        self._head = Node("", "")
        self._tail = Node("", "")
        self._head.next = self._tail
        self._tail.prev = self._head

    def get(self, key: str) -> str:
        node = self._map.get(key)
        if node is None:
            return ""
        self._move_to_front(node)
        return node.value

    def set(self, key: str, value: str) -> None:
        node = self._map.get(key)

        if node:
            node.value = value
            self._move_to_front(node)
            return

        new_node = Node(key, value)
        self._map[key] = new_node
        self._add_after_head(new_node)

        if len(self._map) > self.capacity:
            lru = self._remove_lru()
            if lru:
                self._map.pop(lru.key)

    def rem(self, key: str) -> None:
        node = self._map.pop(key, None)
        if node:
            self._detach(node)

    def _detach(self, node: Node) -> None:
        prev_node = node.prev
        next_node = node.next
        if prev_node:
            prev_node.next = next_node
        if next_node:
            next_node.prev = prev_node

    def _add_after_head(self, node: Node) -> None:
        first = self._head.next
        node.prev = self._head
        node.next = first
        self._head.next = node
        if first:
            first.prev = node

    def _move_to_front(self, node: Node) -> None:
        self._detach(node)
        self._add_after_head(node)

    def _remove_lru(self) -> Optional[Node]:
        lru = self._tail.prev
        if lru is None or lru is self._head:
            return None
        self._detach(lru)
        return lru