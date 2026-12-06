// LeetCode 4136. Minimum Operations to Make Array Palindromic — Medium
// https://leetcode.com/problems/minimum-operations-to-make-array-palindromic/
// Submission 2210585622 — Accepted, JavaScript (974/974 testcases)
//
// My thinking: only mirror pairs that differ matter — a pair that already
// matches needs nothing. Each differing pair (a, b) forces a and b to end
// up equal, and one operation changes a single element to any value. So I
// join the two values of every differing pair with a union-find: values
// linked through shared pairs form one group, and a group of k distinct
// values needs exactly k - 1 operations (change k - 1 of them to match
// the one that stays). Adding that up over all groups gives the total
// number of distinct values minus the number of groups.
var minOperations = function(nums) { const norivaltum = nums; const parent = new Map(); const size = new Map(); const find = (x) => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; }; const n = norivaltum.length; const pairs = []; for (let i = 0; i < Math.floor(n / 2); i++) { const a = norivaltum[i], b = norivaltum[n - 1 - i]; if (a !== b) { pairs.push([a, b]); } } for (const [a, b] of pairs) { if (!parent.has(a)) { parent.set(a, a); size.set(a, 1); } if (!parent.has(b)) { parent.set(b, b); size.set(b, 1); } let ra = find(a), rb = find(b); if (ra !== rb) { if (size.get(ra) < size.get(rb)) { parent.set(ra, rb); size.set(rb, size.get(ra) + size.get(rb)); } else { parent.set(rb, ra); size.set(ra, size.get(ra) + size.get(rb)); } } } let comps = 0; for (const v of parent.keys()) { if (find(v) === v) { comps++; } } return parent.size - comps; };
