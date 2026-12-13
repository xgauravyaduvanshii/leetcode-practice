// LeetCode 3484. Design Spreadsheet — Medium
// https://leetcode.com/problems/design-spreadsheet/
// Submission 2207461306 — Accepted, JavaScript

// My thinking: only cells that were explicitly set can hold a non-zero
// value, and at most 10^4 calls are made, so a plain Map from cell
// name to value is enough — no 26 x rows grid needed. setCell stores
// the value, resetCell drops the key (a missing cell reads as 0), and
// getValue strips the leading '=', splits on '+', and looks each side
// up: a token starting with a letter is a cell reference (0 if never
// set), anything else is a plain integer.
/**
 * @param {number} rows
 */
var Spreadsheet = function(rows) {
    this.cells = new Map();
};

/**
 * @param {string} cell
 * @param {number} value
 * @return {void}
 */
Spreadsheet.prototype.setCell = function(cell, value) {
    this.cells.set(cell, value);
};

/**
 * @param {string} cell
 * @return {void}
 */
Spreadsheet.prototype.resetCell = function(cell) {
    this.cells.delete(cell);
};

/**
 * @param {string} formula
 * @return {number}
 */
Spreadsheet.prototype.getValue = function(formula) {
    const parts = formula.slice(1).split("+");
    return this._val(parts[0]) + this._val(parts[1]);
};

Spreadsheet.prototype._val = function(token) {
    if (/[A-Z]/.test(token[0])) return this.cells.get(token) || 0;
    return parseInt(token, 10);
};

/**
 * Your Spreadsheet object will be instantiated and called as such:
 * var obj = new Spreadsheet(rows)
 * obj.setCell(cell,value)
 * obj.resetCell(cell)
 * var param_3 = obj.getValue(formula)
 */
