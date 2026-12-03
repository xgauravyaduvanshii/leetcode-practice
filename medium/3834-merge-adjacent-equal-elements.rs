// LeetCode 3834. Merge Adjacent Equal Elements — Medium
// https://leetcode.com/problems/merge-adjacent-equal-elements/
// Submission 2208592711 — Accepted, Rust (1113/1113)
//
// My thinking: merging the leftmost equal adjacent pair first is
// the same as scanning left to right with a stack — when the new
// value equals the stack top, the two merge into their sum, and the
// sum may in turn equal the new top, so I keep merging while the top
// matches. Each element is pushed and popped at most once, so the
// whole pass is linear and the stack at the end is exactly the array
// after all possible merges. Values can grow beyond i32 (repeated
// doubling), so the stack holds i64.
impl Solution {
    pub fn merge_adjacent(nums: Vec<i32>) -> Vec<i64> {
        let mut stack: Vec<i64> = Vec::new();
        for x in nums {
            let mut cur = x as i64;
            while let Some(&top) = stack.last() {
                if top == cur {
                    cur += stack.pop().unwrap();
                } else {
                    break;
                }
            }
            stack.push(cur);
        }
        stack
    }
}
