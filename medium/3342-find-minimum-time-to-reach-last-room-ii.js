// LeetCode 3342. Find Minimum Time to Reach Last Room II — Medium
// https://leetcode.com/problems/find-minimum-time-to-reach-last-room-ii/
// Submission 2207129119 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — the cost of a step
// alternates between one and two seconds, and I may have to wait until
// the next room opens, so the earliest I can enter a neighbour is the
// later of my current time and its opening time, plus this step's cost.
// The cost depends on the parity of the steps taken so far, so the
// Dijkstra state is (row, column, parity). Waiting can never make me
// arrive earlier, so the first time the last room leaves the priority
// queue is the answer.

/**
 * @param {number[][]} moveTime
 * @return {number}
 */
var minTimeToReach = function(moveTime) {
    const n = moveTime.length;
    const m = moveTime[0].length;
    const INF = Number.MAX_SAFE_INTEGER;
    // dist[i][j][p]: earliest arrival at (i, j) having made p steps
    // modulo 2 so far (p == 0 means the next step costs 1 second).
    const dist = Array.from({ length: n }, () =>
        Array.from({ length: m }, () => [INF, INF]));
    dist[0][0][0] = 0;

    // Minimal binary heap of [time, i, j, parity].
    const heap = [[0, 0, 0, 0]];
    const swap = (a, b) => { const t = heap[a]; heap[a] = heap[b]; heap[b] = t; };
    const push = (item) => {
        heap.push(item);
        let i = heap.length - 1;
        while (i > 0) {
            const parent = (i - 1) >> 1;
            if (heap[parent][0] <= heap[i][0]) break;
            swap(parent, i);
            i = parent;
        }
    };
    const pop = () => {
        const top = heap[0];
        const last = heap.pop();
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const left = 2 * i + 1;
                const right = 2 * i + 2;
                let smallest = i;
                if (left < heap.length && heap[left][0] < heap[smallest][0]) smallest = left;
                if (right < heap.length && heap[right][0] < heap[smallest][0]) smallest = right;
                if (smallest === i) break;
                swap(i, smallest);
                i = smallest;
            }
        }
        return top;
    };

    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (heap.length > 0) {
        const [d, i, j, p] = pop();
        if (d !== dist[i][j][p]) continue;
        if (i === n - 1 && j === m - 1) return d;
        const cost = p === 0 ? 1 : 2;
        for (const [di, dj] of dirs) {
            const ni = i + di;
            const nj = j + dj;
            if (ni < 0 || ni >= n || nj < 0 || nj >= m) continue;
            const nd = Math.max(d, moveTime[ni][nj]) + cost;
            if (nd < dist[ni][nj][1 - p]) {
                dist[ni][nj][1 - p] = nd;
                push([nd, ni, nj, 1 - p]);
            }
        }
    }
    return Math.min(dist[n - 1][m - 1][0], dist[n - 1][m - 1][1]);
};
