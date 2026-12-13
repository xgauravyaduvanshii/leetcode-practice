# LeetCode 3484. Design Spreadsheet — Medium
# https://leetcode.com/problems/design-spreadsheet/
# Submission 2207460225 — Accepted, Python3

# My thinking: only cells that were explicitly set can hold a non-zero
# value, and at most 10^4 calls are made, so a plain dict from cell
# name to value is enough — no 26 x rows grid needed. setCell stores
# the value, resetCell drops the key (a missing cell reads as 0), and
# getValue strips the leading '=', splits on '+', and looks each side
# up: a token starting with a letter is a cell reference (0 if never
# set), anything else is a plain integer.

class Spreadsheet:

    def __init__(self, rows: int):
        self.cells = {}

    def setCell(self, cell: str, value: int) -> None:
        self.cells[cell] = value

    def resetCell(self, cell: str) -> None:
        self.cells.pop(cell, None)

    def getValue(self, formula: str) -> int:
        x, y = formula[1:].split("+")
        return self._val(x) + self._val(y)

    def _val(self, token: str) -> int:
        if token[0].isalpha():
            return self.cells.get(token, 0)
        return int(token)


# Your Spreadsheet object will be instantiated and called as such:
# obj = Spreadsheet(rows)
# obj.setCell(cell,value)
# obj.resetCell(cell)
# param_3 = obj.getValue(formula)
