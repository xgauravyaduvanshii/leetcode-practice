// LeetCode 3776. Minimum Moves to Balance Circular Array — Medium
// https://leetcode.com/problems/minimum-moves-to-balance-circular-array/
// Submission 2208440093 — Accepted, JavaScript (1014/1014)
//
// My thinking: there is at most one negative spot, so the whole job
// is feeding exactly that deficit from the positive spots. Moving
// one unit across one edge costs one move, so on a circle the
// cheapest route from a donor is the shorter of the two arcs. I
// take from the nearest donors first — any unit taken from a
// farther donor could be swapped for a nearer one without costing
// more — and if the total balance is negative, or the donors cannot
// cover the deficit, the answer is -1.
/**
 * @param {number[]} balance
 * @return {number}
 */
var minMoves = function(balance) {
    const n = balance.length;
    const total = balance.reduce((a, b) => a + b, 0);
    if (total < 0) {
        return -1;
    }
    let neg = -1;
    for (let i = 0; i < n; i++) {
        if (balance[i] < 0) {
            neg = i;
            break;
        }
    }
    if (neg === -1) {
        return 0;
    }
    let need = -balance[neg];
    const donors = [];
    for (let i = 0; i < n; i++) {
        if (balance[i] > 0) {
            let d = Math.abs(i - neg);
            d = Math.min(d, n - d);
            donors.push([d, balance[i]]);
        }
    }
    donors.sort((a, b) => a[0] - b[0]);
    let cost = 0;
    for (const [d, v] of donors) {
        const take = Math.min(need, v);
        cost += take * d;
        need -= take;
        if (need === 0) {
            break;
        }
    }
    return need === 0 ? cost : -1;
};
