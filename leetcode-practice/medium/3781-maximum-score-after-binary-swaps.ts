// LeetCode 3781. Maximum Score After Binary Swaps — Medium
// https://leetcode.com/problems/maximum-score-after-binary-swaps/
// Submission 2208534871 — Accepted, TypeScript (865/865)
//
// My thinking: a '1' can only slide left past '0's, never right, so
// after any swaps the 1s occupy some positions no further right than
// their original ones. Scanning left to right, each position i is
// reachable by a 1 exactly when at least one 1 has appeared at or
// before i — and the best score puts the largest available number
// under each such 1. I keep a max-heap of the numbers seen so far;
// whenever s[i] is '1', I pop the largest and add it to the score.
function maximumScore(nums: number[], s: string): number {
    const heap: number[] = [];
    const push = (x: number): void => {
        heap.push(x);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p] >= heap[i]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = (): number => {
        const top = heap[0];
        const last = heap.pop() as number;
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            while (true) {
                const l = 2 * i + 1;
                const r = 2 * i + 2;
                let m = i;
                if (l < heap.length && heap[l] > heap[m]) m = l;
                if (r < heap.length && heap[r] > heap[m]) m = r;
                if (m === i) break;
                [heap[m], heap[i]] = [heap[i], heap[m]];
                i = m;
            }
        }
        return top;
    };
    let ans = 0;
    for (let i = 0; i < nums.length; i++) {
        push(nums[i]);
        if (s[i] === '1') ans += pop();
    }
    return ans;
}
