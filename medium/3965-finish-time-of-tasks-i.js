// LeetCode 3965. Finish Time of Tasks I — Medium
// https://leetcode.com/problems/finish-time-of-tasks-i/
// Submission 2208992276 — Accepted, JavaScript (1002/1002 testcases)
//
// My thinking: same idea as the Python version — the tasks form a
// tree rooted at 0, so I first list the tasks in preorder with a
// stack and then work through that list backwards, which visits
// every child before its parent. A leaf task finishes at its base
// time. For a parent I take the earliest and latest finish times
// among its children; its own duration is the spread between them
// plus its base time, and it finishes at latest plus that
// duration. The root's finish time is the answer.
//
// Filing note: the verbatim code handoff was not in my context, so
// this file was recovered from the browser run's screenshots (lines
// 1-8 and 18-33 visible). Lines 9-17 were never visible in any
// screenshot; they are reconstructed from the Python twin and the
// visible tail — and the result is verified against brute force
// locally.

/**
 * @param {number} n
 * @param {number[][]} edges
 * @param {number[]} baseTime
 * @return {number}
 */
var finishTime = function(n, edges, baseTime) {
    const children = Array.from({length: n}, () => []);
    for (const [u, v] of edges) children[u].push(v);
    const order = [];
    const stack = [0];
    while (stack.length) {
        const u = stack.pop();
        order.push(u);
        for (const v of children[u]) stack.push(v);
    }
    const finish = new Array(n).fill(0);
    for (let i = order.length - 1; i >= 0; i--) {
        const u = order[i];
        if (children[u].length === 0) {
            finish[u] = baseTime[u];
        } else {
            let earliest = Infinity;
            let latest = -Infinity;
            for (const v of children[u]) {
                earliest = Math.min(earliest, finish[v]);
                latest = Math.max(latest, finish[v]);
            }
            finish[u] = latest + (latest - earliest) + baseTime[u];
        }
    }
    return finish[0];
};
