// LeetCode 2895. Minimum Processing Time — Medium
// https://leetcode.com/problems/minimum-processing-time/
// Submission 2205971896 — Accepted, Rust
//
// My thinking: same idea as the Python version — sort the
// processors earliest-first and the tasks longest-first, give the
// 4 longest tasks to the earliest processor, the next 4 to the
// next, and take the largest start time plus its longest task.
impl Solution {
    pub fn min_processing_time(mut processor_time: Vec<i32>, mut tasks: Vec<i32>) -> i32 {
        processor_time.sort();
        tasks.sort_by(|a, b| b.cmp(a));
        let mut ans = 0;
        for (i, &p) in processor_time.iter().enumerate() {
            ans = ans.max(p + tasks[4 * i]);
        }
        ans
    }
}
