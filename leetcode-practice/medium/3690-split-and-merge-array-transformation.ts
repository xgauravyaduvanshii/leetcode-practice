// LeetCode 3690. Split and Merge Array Transformation — Medium
// https://leetcode.com/problems/split-and-merge-array-transformation/
// Submission 2208153766 — Accepted, TypeScript (535/535)
//
// My thinking: same idea as the Python version — with at
// most 6 elements there are at most 6! = 720 distinct
// orderings, so I breadth-first search over array states:
// from a state I try every removal of a contiguous block
// [l..r] and every re-insertion position in what remains,
// which is exactly one split-and-merge operation. States
// are keyed by their comma-joined form in a visited set,
// and the first time the target state is generated its
// distance is the minimum number of operations.
// O(720 * n^3) time, O(720) extra space.
function minSplitMerge(nums1: number[], nums2: number[]): number {
    const key = (arr: number[]): string => arr.join(",");
    const start = [...nums1];
    const targetKey = key(nums2);
    if (key(start) === targetKey) return 0;
    const seen = new Set<string>([key(start)]);
    const queue: [number[], number][] = [[start, 0]];
    while (queue.length > 0) {
        const [state, dist] = queue.shift()!;
        const n = state.length;
        for (let l = 0; l < n; l++) {
            for (let r = l; r < n; r++) {
                const block = state.slice(l, r + 1);
                const rest = [...state.slice(0, l), ...state.slice(r + 1)];
                for (let pos = 0; pos <= rest.length; pos++) {
                    const next = [...rest.slice(0, pos), ...block, ...rest.slice(pos)];
                    const nextKey = key(next);
                    if (nextKey === targetKey) return dist + 1;
                    if (!seen.has(nextKey)) {
                        seen.add(nextKey);
                        queue.push([next, dist + 1]);
                    }
                }
            }
        }
    }
    return -1;
}
