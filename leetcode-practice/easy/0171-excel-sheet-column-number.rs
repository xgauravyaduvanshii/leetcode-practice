// LeetCode 171. Excel Sheet Column Number — Easy
// https://leetcode.com/problems/excel-sheet-column-number/
// Submission 2213110325 — Accepted, Rust

// My thinking: this is just base 26, except A is 1,
// not 0. I go through the letters left to right,
// multiply what I have so far by 26, and add the
// value of the next letter.
impl Solution {
    pub fn title_to_number(column_title: String) -> i32 {
        let mut result = 0;
        for c in column_title.chars() {
            result = result * 26 + (c as i32 - 'A' as i32 + 1);
        }
        result
    }
}
