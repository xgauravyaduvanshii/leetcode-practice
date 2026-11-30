// LeetCode 3143. Maximum Points Inside the Square — Medium
// https://leetcode.com/problems/maximum-points-inside-the-square/
// Submission 2206731581 — Accepted, Rust
//
// My thinking: same idea as the Python version — sort points by
// max(|x|, |y|), grow the square layer by layer, and stop at the
// first layer whose tags repeat within the layer or clash with an
// earlier layer; the accepted layers' point count is the answer.

impl Solution {
    pub fn max_points_inside_square(points: Vec<Vec<i32>>, s: String) -> i32 {
        let mut idx: Vec<usize> = (0..points.len()).collect();
        idx.sort_by_key(|&i| points[i][0].abs().max(points[i][1].abs()));
        let sb = s.as_bytes();
        let mut seen = [false; 26];
        let mut ans = 0;
        let mut i = 0;
        while i < idx.len() {
            let d = points[idx[i]][0].abs().max(points[idx[i]][1].abs());
            let mut j = i;
            let mut tags: Vec<usize> = Vec::new();
            while j < idx.len() && points[idx[j]][0].abs().max(points[idx[j]][1].abs()) == d {
                tags.push((sb[idx[j]] - b'a') as usize);
                j += 1;
            }
            let mut local = [false; 26];
            let mut bad = false;
            for &t in &tags {
                if local[t] || seen[t] {
                    bad = true;
                    break;
                }
                local[t] = true;
            }
            if bad {
                break;
            }
            for &t in &tags {
                seen[t] = true;
            }
            ans += tags.len() as i32;
            i = j;
        }
        ans
    }
}
