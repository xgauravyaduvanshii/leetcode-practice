// LeetCode 118. Pascal's Triangle — Easy
// https://leetcode.com/problems/pascals-triangle/
// Submission 2213090053 — Accepted, Rust

// My thinking: every row starts and ends with 1, and
// each number in the middle is the sum of the two
// numbers above it. So I build the triangle row by
// row, using the previous row I just made.
impl Solution {
    pub fn generate(num_rows: i32) -> Vec<Vec<i32>> {
        let mut triangle: Vec<Vec<i32>> = vec![vec![1]];
        for i in 1..num_rows as usize {
            let prev = triangle.last().unwrap().clone();
            let mut row = vec![1];
            for j in 1..i {
                row.push(prev[j - 1] + prev[j]);
            }
            row.push(1);
            triangle.push(row);
        }
        triangle
    }
}
