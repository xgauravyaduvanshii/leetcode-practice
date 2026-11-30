// LeetCode 3006. Find Beautiful Indices in the Given Array I — Medium
// https://leetcode.com/problems/find-beautiful-indices-in-the-given-array-i/
// Submission 2206296247 — Accepted, Rust
//
// My thinking: same idea as the Python version — an index is
// beautiful when the string a starts there and some occurrence of
// b starts within k positions of it. I list every start of a and
// every start of b (both lists come out sorted), then for each
// a-start I binary-search the b-starts for the first one at or
// after i - k and check whether it is still at most i + k away.
impl Solution {
    pub fn beautiful_indices(s: String, a: String, b: String, k: i32) -> Vec<i32> {
        let sb = s.as_bytes();
        let ab = a.as_bytes();
        let bb = b.as_bytes();
        let mut a_pos: Vec<i32> = Vec::new();
        let mut b_pos: Vec<i32> = Vec::new();
        for (i, w) in sb.windows(ab.len()).enumerate() { if w == ab { a_pos.push(i as i32); } }
        for (j, w) in sb.windows(bb.len()).enumerate() { if w == bb { b_pos.push(j as i32); } }
        let mut res: Vec<i32> = Vec::new();
        for &i in &a_pos { let p = b_pos.partition_point(|&j| j < i - k); if p < b_pos.len() && b_pos[p] <= i + k { res.push(i); } }
        res
    }
}
