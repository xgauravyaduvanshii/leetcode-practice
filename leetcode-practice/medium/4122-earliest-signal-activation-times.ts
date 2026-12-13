// LeetCode 4122. Earliest Signal Activation Times — Medium
// https://leetcode.com/problems/earliest-signal-activation-times/
// Submission 2209524304 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — node 0 is active at
// time 0. I push every signal into a min-heap by arrival time and
// process them in order: each arrival counts toward its target,
// because there is at most one edge per ordered pair, so arrivals
// come from distinct neighbours. When a node's count reaches its
// required number, that arrival time is its earliest activation time,
// and it immediately sends its own signals. Nodes that never reach
// their count stay -1. (TypeScript has no built-in heap, so the code
// uses a small hand-rolled binary heap.)
function earliestActivationTimes(n: number, edges: number[][], requiredSignals: number[]): number[] {
    const adj: [number, number][][] = Array.from({ length: n }, () => []);
    for (const [u, v, d] of edges) adj[u].push([v, d]);
    const ans: number[] = new Array(n).fill(-1);
    ans[0] = 0;
    const active: boolean[] = new Array(n).fill(false);
    active[0] = true;
    const cnt: number[] = new Array(n).fill(0);
    const heap: [number, number][] = [];
    const push = (t: number, v: number): void => {
        heap.push([t, v]);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p][0] <= heap[i][0]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = (): [number, number] => {
        const top = heap[0];
        const last = heap.pop()!;
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let s = i;
                if (l < heap.length && heap[l][0] < heap[s][0]) s = l;
                if (r < heap.length && heap[r][0] < heap[s][0]) s = r;
                if (s === i) break;
                [heap[i], heap[s]] = [heap[s], heap[i]];
                i = s;
            }
        }
        return top;
    };
    for (const [v, d] of adj[0]) push(d, v);
    while (heap.length > 0) {
        const [t, v] = pop();
        if (active[v]) continue;
        cnt[v]++;
        if (cnt[v] === requiredSignals[v]) {
            active[v] = true;
            ans[v] = t;
            for (const [w, d] of adj[v]) push(t + d, w);
        }
    }
    return ans;
};
