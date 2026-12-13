// LeetCode 38. Count and Say — Easy
// https://leetcode.com/problems/count-and-say/
// Submission 2213067100 — Accepted, Rust

// My thinking: I start from "1" and build each next term
// by reading the previous one out loud — counting each run
// of equal digits and writing "how many, then which digit".
impl Solution {
    pub fn count_and_say(n: i32) -> String {
        let mut current = "1".to_string();
        for _ in 1..n {
            let mut next = String::new();
            let bytes = current.as_bytes();
            let mut i = 0;
            while i < bytes.len() {
                let mut j = i;
                while j < bytes.len() && bytes[j] == bytes[i] {
                    j += 1;
                }
                // j - i is how many times this digit repeats in a row.
                next.push_str(&(j - i).to_string());
                next.push(bytes[i] as char);
                i = j;
            }
            current = next;
        }
        current
    }
}
