// LeetCode 2975. Maximum Square Area by Removing Fences From a Field — Medium
// https://leetcode.com/problems/maximum-square-area-by-removing-fences-from-a-field/
// Submission 2206250598 — Accepted, Rust
//
// My thinking: same idea as the Python version — a square's side
// must be a gap between two horizontal fences (including the field
// edges 1 and m) and also a gap between two vertical fences (edges
// 1 and n). I collect every possible horizontal gap into a set,
// then check every vertical gap against that set and keep the
// biggest one that appears in both. If no gap matches, there is no
// square and I return -1; otherwise the answer is the best side
// squared, modulo 1_000_000_007. Gaps use i64 so the square fits.
use std::collections::HashSet;

impl Solution {
    pub fn maximize_square_area(m: i32, n: i32, h_fences: Vec<i32>, v_fences: Vec<i32>) -> i32 {
        let mut h = h_fences;
        h.push(1);
        h.push(m);
        let mut v = v_fences;
        v.push(1);
        v.push(n);
        let mut h_diffs: HashSet<i64> = HashSet::new();
        for i in 0..h.len() {
            for j in i + 1..h.len() {
                h_diffs.insert((h[i] as i64 - h[j] as i64).abs());
            }
        }
        let mut best: i64 = 0;
        for i in 0..v.len() {
            for j in i + 1..v.len() {
                let d = (v[i] as i64 - v[j] as i64).abs();
                if d > best && h_diffs.contains(&d) {
                    best = d;
                }
            }
        }
        if best == 0 {
            return -1;
        }
        ((best * best) % 1000000007) as i32
    }
}
