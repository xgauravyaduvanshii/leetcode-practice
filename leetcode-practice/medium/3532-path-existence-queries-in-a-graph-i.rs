// 3532. Path Existence Queries in a Graph I (Medium)
// https://leetcode.com/problems/path-existence-queries-in-a-graph-i/
// Submission 2207688412 -- Accepted, Rust (551/551)

impl Solution {
    pub fn path_existence_queries(n: i32, nums: Vec<i32>, max_diff: i32, queries: Vec<Vec<i32>>) -> Vec<bool> {
        // My thinking:
        // Same block idea as the Python version: nums is sorted, so
        // neighbours i and i + 1 are joined exactly when their gap is
        // at most maxDiff, and the graph falls into contiguous blocks
        // split at every wider gap. Two nodes connect exactly when
        // they share a block id, so one pass hands out the ids and
        // each query is just comparing two of them.
        let n = n as usize;
        let mut comp = vec![0i32; n];
        for i in 1..n {
            comp[i] = comp[i - 1] + if nums[i] - nums[i - 1] > max_diff { 1 } else { 0 };
        }
        queries.iter().map(|q| comp[q[0] as usize] == comp[q[1] as usize]).collect()
    }
}
