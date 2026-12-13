# LeetCode 2408. Design SQL — Medium
# https://leetcode.com/problems/design-sql/
# Submission 2211424705 — Accepted, Python3
#
# My thinking: I keep per-table column counts, rows keyed by
# an auto-increment id, and a next-id counter that never goes
# back after a removal. Select returns "<null>" for anything
# invalid, and export joins each row as "id,cell,cell".
# NOTE: LeetCode offers no MySQL language for this
# class-design problem — the editor presents the Python3 stub,
# so it was solved (and is filed) in Python3.

from typing import List


class SQL:

    def __init__(self, names: List[str], columns: List[int]):
        self.columns = {}
        self.rows = {}
        self.next_id = {}
        for name, column_count in zip(names, columns):
            self.columns[name] = column_count
            self.rows[name] = {}
            self.next_id[name] = 1

    def ins(self, name: str, row: List[str]) -> bool:
        if name not in self.columns:
            return False
        if len(row) != self.columns[name]:
            return False
        row_id = self.next_id[name]
        self.rows[name][row_id] = list(row)
        self.next_id[name] += 1
        return True

    def rmv(self, name: str, rowId: int) -> None:
        if name in self.rows:
            self.rows[name].pop(rowId, None)

    def sel(self, name: str, rowId: int, columnId: int) -> str:
        if name not in self.columns:
            return "<null>"
        if rowId not in self.rows[name]:
            return "<null>"
        if columnId < 1 or columnId > self.columns[name]:
            return "<null>"
        return self.rows[name][rowId][columnId - 1]

    def exp(self, name: str) -> List[str]:
        if name not in self.rows:
            return []
        return [str(row_id) + "," + ",".join(row) for row_id, row in sorted(self.rows[name].items())]
