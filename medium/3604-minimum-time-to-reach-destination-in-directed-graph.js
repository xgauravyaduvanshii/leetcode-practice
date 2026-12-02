// LeetCode 3604. Minimum Time to Reach Destination in Directed Graph — Medium
// https://leetcode.com/problems/minimum-time-to-reach-destination-in-directed-graph/
// Submission 2207871943 — Accepted, JavaScript (530/530)
//
// My thinking: same idea as the Python version — Dijkstra over
// arrival times. An edge [u, v, start, end] can only be departed
// on at a time t with start <= t <= end, so from arrival time t
// at u I depart at max(t, start) — waiting at u until the edge
// opens — and arrive at v at depart + 1. If t > end the edge is
// already closed and can never be used from this arrival.
// Arriving earlier can never hurt: every later departure arrives
// no earlier (the FIFO property), so the first time the
// destination is popped from the min-heap its time is minimal.
// If the heap empties first, the destination is unreachable.
// A small binary heap backs the priority queue.
/**
 * @param {number} n
 * @param {number[][]} edges
 * @return {number}
 */
var minTime = function(n, edges) {
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v, start, end] of edges) {
        adj[u].push([v, start, end]);
    }
    const INF = Infinity;
    const dist = new Array(n).fill(INF);
    dist[0] = 0;
    // Binary min-heap of [time, node] pairs.
    const heap = [[0, 0]];
    function swap(i, j) {
        const tmp = heap[i];
        heap[i] = heap[j];
        heap[j] = tmp;
    }
    function push(item) {
        heap.push(item);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p][0] <= heap[i][0]) break;
            swap(p, i);
            i = p;
        }
    }
    function pop() {
        const top = heap[0];
        const last = heap.pop();
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = 2 * i + 2;
                let s = i;
                if (l < heap.length && heap[l][0] < heap[s][0]) s = l;
                if (r < heap.length && heap[r][0] < heap[s][0]) s = r;
                if (s === i) break;
                swap(i, s);
                i = s;
            }
        }
        return top;
    }
    while (heap.length > 0) {
        const [t, u] = pop();
        if (t > dist[u]) continue;
        if (u === n - 1) return t;
        for (const [v, start, end] of adj[u]) {
            if (t > end) continue;
            const arrival = Math.max(t, start) + 1;
            if (arrival < dist[v]) {
                dist[v] = arrival;
                push([arrival, v]);
            }
        }
    }
    return -1;
};
