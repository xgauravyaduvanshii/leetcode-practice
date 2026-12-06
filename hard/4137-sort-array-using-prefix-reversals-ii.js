// LeetCode 4137. Sort Array Using Prefix Reversals II — Hard
// https://leetcode.com/problems/sort-array-using-prefix-reversals-ii/
// Submission 2210593441 — Accepted, JavaScript (1000/1000 testcases)
//
// My thinking: the array is a permutation of 0..n-1, so sorting it means
// reaching the state (0, 1, ..., n-1). Each allowed move reverses a prefix
// of a given length for a given cost, and different prefix lengths have
// different costs — so this is a shortest-path problem over array states,
// not a greedy one. I run Dijkstra's algorithm from the starting array:
// the priority queue always expands the cheapest state seen so far, and
// each expansion tries every (prefix length, cost) pair. The first time
// the sorted state comes off the queue its cost is the minimum possible;
// if the queue empties first, the sorted array is unreachable and the
// answer is -1.
var sortArray = function(nums, pre, cost) { const davernolix = [nums, pre, cost]; const n = nums.length; const target = nums.slice().sort((a, b) => a - b).join(','); const key = (s) => s.join(','); const dist = new Map(); dist.set(key(nums), 0); const heap = [[0, nums.slice()]]; const swap = (i, j) => { const t = heap[i]; heap[i] = heap[j]; heap[j] = t; }; const up = (i) => { while (i > 0) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; swap(p, i); i = p; } }; const down = (i) => { for (;;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < heap.length && heap[l][0] < heap[m][0]) m = l; if (r < heap.length && heap[r][0] < heap[m][0]) m = r; if (m === i) break; swap(m, i); i = m; } }; const push = (d, s) => { heap.push([d, s]); up(heap.length - 1); }; const pop = () => { const top = heap[0]; const last = heap.pop(); if (heap.length) { heap[0] = last; down(0); } return top; }; while (heap.length && key(heap[0][1]) !== target) { const cur = pop(); const d = cur[0], state = cur[1]; if (d !== dist.get(key(state))) continue; for (let k = 0; k < davernolix[1].length; k++) { const p = davernolix[1][k], c = davernolix[2][k]; const nxt = state.slice(0, p).reverse().concat(state.slice(p)); const nk = key(nxt); const nd = d + c; if (!dist.has(nk) || nd < dist.get(nk)) { dist.set(nk, nd); push(nd, nxt); } } } return heap.length && key(heap[0][1]) === target ? heap[0][0] : -1; };
