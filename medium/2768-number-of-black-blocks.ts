// LeetCode 2768. Number of Black Blocks — Medium
// https://leetcode.com/problems/number-of-black-blocks/
// Submission 2205259098 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — each black
// cell touches at most four blocks, so count black cells per
// block top-left corner; the zero-black blocks are the rest.
function countBlackBlocks(m: number, n: number, coordinates: number[][]): number[] {
    const blocks = new Map<string, number>();
    for (const [x, y] of coordinates) {
        for (const [dx, dy] of [[-1, -1], [-1, 0], [0, -1], [0, 0]]) {
            const bx = x + dx, by = y + dy;
            if (bx >= 0 && bx < m - 1 && by >= 0 && by < n - 1) {
                const key = bx + "," + by;
                blocks.set(key, (blocks.get(key) ?? 0) + 1);
            }
        }
    }
    const ans = [0, 0, 0, 0, 0];
    ans[0] = (m - 1) * (n - 1) - blocks.size;
    for (const c of blocks.values()) ans[c]++;
    return ans;
}
