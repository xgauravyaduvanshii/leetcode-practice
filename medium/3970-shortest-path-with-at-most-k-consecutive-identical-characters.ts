// LeetCode 3970. Shortest Path With At Most K Consecutive Identical Characters — Medium
// https://leetcode.com/problems/shortest-path-with-at-most-k-consecutive-identical-characters/
// Submission 2209111969 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — the path's label
// string must never contain more than k identical characters in a
// row, so the state has to remember how long the current run of
// identical characters is: Dijkstra over (node, run). An edge to a
// different label resets the run to 1, an edge to the same label
// extends it by 1 (only while run < k). The first time any state at
// a node is popped it holds the shortest distance to that node, so
// the different-label edges out of a node only ever need relaxing
// once — the resetDone flag does that.
// TypeScript has no built-in heap, so a small binary heap is written
// inline with push and pop helpers.
function shortestPath(n: number, edges: number[][], labels: string, k: number): number {
    if (n === 1) return 0;
    const same: [number, number][][] = Array.from({ length: n }, () => []);
    const diff: [number, number][][] = Array.from({ length: n }, () => []);
    for (const [u, v, w] of edges) {
        if (labels[u] === labels[v]) same[u].push([v, w]);
        else diff[u].push([v, w]);
    }
    const K = k + 1;
    const dist: number[] = new Array(n * K).fill(Infinity);
    dist[1] = 0;
    const heap: [number, number, number][] = [[0, 0, 1]];
    const resetDone = new Uint8Array(n);
    const target = n - 1;
    const push = (item: [number, number, number]) => {
        heap.push(item);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p][0] <= heap[i][0]) break;
            const tmp = heap[p]; heap[p] = heap[i]; heap[i] = tmp;
            i = p;
        }
    };
    const pop = (): [number, number, number] => {
        const top = heap[0];
        const last = heap.pop()!;
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = 2 * i + 2;
                let m = i;
                if (l < heap.length && heap[l][0] < heap[m][0]) m = l;
                if (r < heap.length && heap[r][0] < heap[m][0]) m = r;
                if (m === i) break;
                const tmp = heap[m]; heap[m] = heap[i]; heap[i] = tmp;
                i = m;
            }
        }
        return top;
    };
    while (heap.length > 0) {
        const [d, u, r] = pop();
        if (d !== dist[u * K + r]) continue;
        if (u === target) return d;
        if (!resetDone[u]) {
            resetDone[u] = 1;
            for (const [v, w] of diff[u]) {
                const nd = d + w;
                const idx = v * K + 1;
                if (nd < dist[idx]) {
                    dist[idx] = nd;
                    push([nd, v, 1]);
                }
            }
        }
        if (r < k) {
            const nr = r + 1;
            for (const [v, w] of same[u]) {
                const nd = d + w;
                const idx = v * K + nr;
                if (nd < dist[idx]) {
                    dist[idx] = nd;
                    push([nd, v, nr]);
                }
            }
        }
    }
    return -1;
};
