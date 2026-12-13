// 2624. Snail Traversal (Medium)
// https://leetcode.com/problems/snail-traversal/
// Submission 2211203450 -- Accepted, JavaScript

// My thinking:
// If the grid dimensions do not multiply out to the array's length, the array
// cannot fill the grid, so I return an empty array. Otherwise I build an
// empty grid of the right size and walk through the input array once, column
// by column. Even columns go top to bottom and odd columns go bottom to top,
// which is exactly the snail pattern, and I place each value into its row and
// column as I go.

/**
 * @param {number} rowsCount
 * @param {number} colsCount
 * @return {Array<Array<number>>}
 */
Array.prototype.snail = function(rowsCount, colsCount) {
    if (rowsCount * colsCount !== this.length) return [];
    const result = Array.from({ length: rowsCount }, () => new Array(colsCount));
    let index = 0;
    for (let col = 0; col < colsCount; col++) {
        if (col % 2 === 0) {
            for (let row = 0; row < rowsCount; row++) {
                result[row][col] = this[index++];
            }
        } else {
            for (let row = rowsCount - 1; row >= 0; row--) {
                result[row][col] = this[index++];
            }
        }
    }
    return result;
};
