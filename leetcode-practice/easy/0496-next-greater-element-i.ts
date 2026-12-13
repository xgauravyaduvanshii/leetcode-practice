// LeetCode 496. Next Greater Element I — Easy
// https://leetcode.com/problems/next-greater-element-i/
// Submission 2213436397 — Accepted, TypeScript

// My thinking: Scan nums2 once with a decreasing stack to record each
// element's next greater value in a map, then look up each element of
// nums1 in that map.
function nextGreaterElement(nums1: number[], nums2: number[]): number[] {
    const next = new Map<number, number>();
    const stack: number[] = [];
    for (const n of nums2) {
        while (stack.length > 0 && stack[stack.length - 1] < n) {
            next.set(stack.pop()!, n);
        }
        stack.push(n);
    }
    while (stack.length > 0) {
        next.set(stack.pop()!, -1);
    }
    return nums1.map((n) => next.get(n)!);
}
