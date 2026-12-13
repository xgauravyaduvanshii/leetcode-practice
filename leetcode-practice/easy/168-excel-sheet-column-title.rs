// LeetCode 168. Excel Sheet Column Title — Easy
// https://leetcode.com/problems/excel-sheet-column-title/
// Submission 2213108895 — Accepted, Rust

// My thinking: column titles are base 26, but
// there is no zero digit — A means 1, not 0. So
// before taking each remainder I shift the number
// down by one, then the letters fall out from the
// right, one at a time.
impl Solution {
    pub fn convert_to_title(column_number: i32) -> String {
        let mut n = column_number;
        let mut title = Vec::new();
        while n > 0 {
            n -= 1;
            title.push((b'A' + (n % 26) as u8) as char);
            n /= 26;
        }
        title.iter().rev().collect()
    }
}
