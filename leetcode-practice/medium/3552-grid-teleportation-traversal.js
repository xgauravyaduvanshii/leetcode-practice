// LeetCode 3552. Grid Teleportation Traversal — Medium
// https://leetcode.com/problems/grid-teleportation-traversal/
// Submission 2207709184 — Accepted, JavaScript (608/608)
//
// My thinking: same idea as the Python version — steps cost 1 and
// a teleport costs 0, so this is a 0-1 BFS over the cells. Walking
// to a neighbour costs one more move, while stepping on a portal
// letter lets me jump to every other cell with that letter for
// free. Each letter may be used only once, and the first time any
// cell of a letter is reached is already at the smallest possible
// distance for that letter — the deque pops in nondecreasing
// distance order — so I clear the letter's list the first time I
// use it and never look at it again. The first time the target
// cell is popped, its distance is the answer; an empty deque
// means it is unreachable.
class Deque {
    constructor() {
        this.front = [];
        this.back = [];
    }
    pushLeft(v) {
        this.front.push(v);
    }
    pushRight(v) {
        this.back.push(v);
    }
    popLeft() {
        if (this.front.length === 0) {
            while (this.back.length > 0) {
                this.front.push(this.back.pop());
            }
        }
        return this.front.pop();
    }
    isEmpty() {
        return this.front.length === 0 && this.back.length === 0;
    }
}

var minMoves = function(matrix) {
    const m = matrix.length;
    const n = matrix[0].length;
    const portals = {};
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            const ch = matrix[r][c];
            if (ch >= "A" && ch <= "Z") {
                if (!portals[ch]) portals[ch] = [];
                portals[ch].push([r, c]);
            }
        }
    }
    const INF = Infinity;
    const dist = Array.from({ length: m }, () => new Array(n).fill(INF));
    dist[0][0] = 0;
    const dq = new Deque();
    dq.pushRight([0, 0]);
    const used = new Set();
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (!dq.isEmpty()) {
        const [r, c] = dq.popLeft();
        const d = dist[r][c];
        if (r === m - 1 && c === n - 1) {
            return d;
        }
        const ch = matrix[r][c];
        if (ch >= "A" && ch <= "Z" && !used.has(ch)) {
            used.add(ch);
            for (const [pr, pc] of portals[ch]) {
                if (d < dist[pr][pc]) {
                    dist[pr][pc] = d;
                    dq.pushLeft([pr, pc]);
                }
            }
        }
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && matrix[nr][nc] !== "#") {
                if (d + 1 < dist[nr][nc]) {
                    dist[nr][nc] = d + 1;
                    dq.pushRight([nr, nc]);
                }
            }
        }
    }
    return -1;
};
