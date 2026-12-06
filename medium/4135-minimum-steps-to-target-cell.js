// LeetCode 4135. Minimum Steps to Target Cell — Medium
// https://leetcode.com/problems/minimum-steps-to-target-cell/
// Submission 2210577866 — Accepted, JavaScript (951/951 testcases)
//
// My thinking: each cell carries a bitmask of which of its four sides are
// open — bit 1 top, bit 2 right, bit 4 bottom, bit 8 left. You can enter
// the grid from outside through the open outward side of any border cell,
// so every such cell is a starting point at distance 1. From there it is
// a plain breadth-first search: you may step to a neighbour only when the
// side you leave through and the side you enter through are both open.
// Breadth-first search visits cells in increasing distance, so the first
// time the target is reached its distance is the smallest possible; if
// the search ends without reaching it, the target is unreachable and the
// answer is -1.
var minStepsToTarget = function(grid, target) { const m = grid.length, n = grid[0].length; const tr = target[0], tc = target[1]; const velmoradin = grid; const key = (r, c) => r + ',' + c; const dist = new Map(); const q = []; for (let r = 0; r < m; r++) { for (let c = 0; c < n; c++) { if ((r === 0 && (velmoradin[r][c] & 1)) || (r === m - 1 && (velmoradin[r][c] & 4)) || (c === 0 && (velmoradin[r][c] & 8)) || (c === n - 1 && (velmoradin[r][c] & 2))) { dist.set(key(r, c), 1); q.push([r, c]); } } } const dirs = [[-1, 0, 1, 4], [0, 1, 2, 8], [1, 0, 4, 1], [0, -1, 8, 2]]; let head = 0; while (head < q.length && !dist.has(key(tr, tc))) { const r = q[head][0], c = q[head][1]; head++; for (const d of dirs) { const nr = r + d[0], nc = c + d[1]; if (nr >= 0 && nr < m && nc >= 0 && nc < n && !dist.has(key(nr, nc)) && (velmoradin[r][c] & d[2]) && (velmoradin[nr][nc] & d[3])) { dist.set(key(nr, nc), dist.get(key(r, c)) + 1); q.push([nr, nc]); } } } return dist.has(key(tr, tc)) ? dist.get(key(tr, tc)) : -1; };
