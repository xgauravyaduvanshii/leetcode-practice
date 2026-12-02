// LeetCode 3650. Minimum Cost Path with Edge Reversals — Medium
// https://leetcode.com/problems/minimum-cost-path-with-edge-reversals/
// Submission 2208031921 — Accepted, TypeScript (699/699)
//
// My thinking: same idea as the Python version — each node's
// switch can be used at most once, turning one incoming edge
// v -> u into the outgoing edge u -> v at twice the cost, for
// a single move. So I build an augmented graph with every
// original directed edge (u -> v, cost w) plus a reversed edge
// (v -> u, cost 2w). A shortest path visits each node at most
// once (all costs are positive), so no node's switch is ever
// used twice along it. Then the answer is Dijkstra from node 0
// to node n - 1, or -1 if node n - 1 is unreachable. TypeScript
// has no built-in heap, so the priority queue is a hand-written
// binary min-heap. O((n + m) log n) time, O(n + m) extra space.
class MinHeap {
    private heap: [number, number][] = [];

    get size(): number {
        return this.heap.length;
    }

    push(item: [number, number]): void {
        this.heap.push(item);
        let i = this.heap.length - 1;
        while (i > 0) {
            const parent = Math.floor((i - 1) / 2);
            if (this.heap[parent][0] <= this.heap[i][0]) break;
            [this.heap[parent], this.heap[i]] = [this.heap[i], this.heap[parent]];
            i = parent;
        }
    }

    pop(): [number, number] {
        const top = this.heap[0];
        const last = this.heap.pop()!;
        if (this.heap.length > 0) {
            this.heap[0] = last;
            let i = 0;
            for (;;) {
                const left = 2 * i + 1;
                const right = 2 * i + 2;
                let smallest = i;
                if (left < this.heap.length && this.heap[left][0] < this.heap[smallest][0]) smallest = left;
                if (right < this.heap.length && this.heap[right][0] < this.heap[smallest][0]) smallest = right;
                if (smallest === i) break;
                [this.heap[smallest], this.heap[i]] = [this.heap[i], this.heap[smallest]];
                i = smallest;
            }
        }
        return top;
    }
}

function minCost(n: number, edges: number[][]): number {
    const graph: [number, number][][] = Array.from({ length: n }, () => []);
    for (const [u, v, w] of edges) {
        graph[u].push([v, w]);
        graph[v].push([u, 2 * w]);
    }
    const INF = Number.MAX_SAFE_INTEGER;
    const dist: number[] = new Array(n).fill(INF);
    dist[0] = 0;
    const heap = new MinHeap();
    heap.push([0, 0]);
    while (heap.size > 0) {
        const [d, u] = heap.pop();
        if (d !== dist[u]) continue;
        if (u === n - 1) return d;
        for (const [v, w] of graph[u]) {
            const nd = d + w;
            if (nd < dist[v]) {
                dist[v] = nd;
                heap.push([nd, v]);
            }
        }
    }
    return -1;
};
