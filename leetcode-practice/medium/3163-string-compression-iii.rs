// LeetCode 3163. String Compression III — Medium
// https://leetcode.com/problems/string-compression-iii/
// Submission 2206744657 — Accepted, Rust
//
// My thinking: same idea as the Python version — walk run by
// run, emitting each run in chunks of at most 9 ("9x" then the
// remainder), since a single count digit cannot exceed 9.

impl Solution {
    pub fn compressed_string(word: String) -> String {
        let bytes = word.as_bytes();
        let mut res = String::new();
        let mut i = 0;
        while i < bytes.len() {
            let mut j = i;
            while j < bytes.len() && bytes[j] == bytes[i] {
                j += 1;
            }
            let mut run = j - i;
            while run > 0 {
                let k = run.min(9);
                res.push_str(&k.to_string());
                res.push(bytes[i] as char);
                run -= k;
            }
            i = j;
        }
        res
    }
}
