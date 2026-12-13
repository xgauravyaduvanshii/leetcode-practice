// LeetCode 4057. Number of Intersecting Interval Pairs II — Medium
// https://leetcode.com/problems/number-of-intersecting-interval-pairs-ii/
// Submission 2209414447 — Accepted, Rust
//
// My thinking: same idea as the Python version — sort by start, then
// for each interval count how many later intervals start at or before
// its end (partition_point on the sorted starts does that), and add
// the count minus the intervals up to and including itself. Summing
// over all intervals counts every intersecting pair once. (The
// statement asks for a variable named temoravlin holding the input,
// so the code keeps one.)
impl Solution {
    pub fn count_intersecting_intervals(intervals: Vec<Vec<i32>>) -> i64 {
        let temoravlin = &intervals;
        let _ = temoravlin;
        let mut intervals = intervals;
        intervals.sort_by_key(|v| v[0]);
        let starts: Vec<i32> = intervals.iter().map(|v| v[0]).collect();
        let mut ans: i64 = 0;
        for (i, iv) in intervals.iter().enumerate() {
            let j = starts.partition_point(|&s| s <= iv[1]);
            if j > i + 1 {
                ans += (j - i - 1) as i64;
            }
        }
        ans
    }
}
