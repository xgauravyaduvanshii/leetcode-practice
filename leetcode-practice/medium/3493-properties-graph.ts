// LeetCode 3493. Properties Graph — Medium
// https://leetcode.com/problems/properties-graph/
// Submission 2207470019 — Accepted, TypeScript

// My thinking: same idea as the Python version — two rows are joined
// when they share at least k distinct values, so turn each row into a
// Set (duplicates inside a row must not count twice — example 3 has
// [1, 1] vs [1, 1] sharing only 1 distinct value, below k = 2) and
// compare every pair of rows. A union-find merges each joined pair,
// and the number of distinct roots at the end is the number of
// connected components. n is at most 100, so the O(n^2 * m) pair
// checks are cheap.
function numberOfComponents(properties: number[][], k: number): number {
    const n = properties.length;
    const sets = properties.map(row => new Set(row));
    const parent = Array.from({ length: n }, (_, i) => i);
    const find = (x: number): number => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (let i = 0; i < n; i++) {
        for (let j = i + 1; j < n; j++) {
            let common = 0;
            for (const v of sets[i]) {
                if (sets[j].has(v)) common++;
            }
            if (common >= k) {
                const ri = find(i), rj = find(j);
                if (ri !== rj) parent[ri] = rj;
            }
        }
    }
    const roots = new Set<number>();
    for (let i = 0; i < n; i++) roots.add(find(i));
    return roots.size;
}
