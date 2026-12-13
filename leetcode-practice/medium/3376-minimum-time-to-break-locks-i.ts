// LeetCode 3376. Minimum Time to Break Locks I — Medium
// https://leetcode.com/problems/minimum-time-to-break-locks-i/
// Submission 2207264790 — Accepted, TypeScript (764/764)

// My thinking:
// Same idea as the Python version. There are at most 8 locks, so I
// try every order with a depth-first search over the unused locks.
// Breaking a lock of strength s with the current factor x takes
// ceil(s / x) minutes, and after the break x grows by k. The total
// time of an order is the sum of those waits, and the answer is the
// smallest total over all orders — only 8! = 40320 of them.
function findMinimumTime(strength: number[], k: number): number {
    const n = strength.length;
    const used = new Array<boolean>(n).fill(false);
    let best = Infinity;

    function dfs(done: number, x: number, total: number): void {
        if (total >= best) return; // No need to finish a worse order.
        if (done === n) {
            best = total;
            return;
        }
        for (let i = 0; i < n; i++) {
            if (used[i]) continue;
            used[i] = true;
            // Minutes until the sword's energy reaches this lock.
            dfs(done + 1, x + k, total + Math.ceil(strength[i] / x));
            used[i] = false;
        }
    }

    dfs(0, 1, 0);
    return best;
};
