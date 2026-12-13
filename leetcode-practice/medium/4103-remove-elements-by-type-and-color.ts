// LeetCode 4103. Remove Elements by Type and Color — Medium
// https://leetcode.com/problems/remove-elements-by-type-and-color/
// Submission 2209488601 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — I scan the elements
// left to right, keeping a stack of runs (type, color, count) of
// consecutive equal elements. When a run's count reaches groupSize
// for its type, the whole group is removable, so I pop it — later
// elements then merge with the run underneath, exactly as removals
// would bring them together. If the stack is empty at the end,
// everything can be removed.
function canRemoveAll(types: number[], colors: number[], groupSize: number[]): boolean {
    const stack: [number, number, number][] = [];
    for (let i = 0; i < types.length; i++) {
        const t = types[i];
        const c = colors[i];
        const top = stack[stack.length - 1];
        if (top && top[0] === t && top[1] === c) {
            top[2]++;
        } else {
            stack.push([t, c, 1]);
        }
        if (stack[stack.length - 1][2] === groupSize[t]) {
            stack.pop();
        }
    }
    return stack.length === 0;
}
