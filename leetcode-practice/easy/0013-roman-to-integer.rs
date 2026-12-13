// LeetCode 13. Roman to Integer — Easy
// https://leetcode.com/problems/roman-to-integer/
// Submission 2213052341 — Accepted, Rust

// My thinking: I go through the string from right to left.
// Normally I just add the value. But if a smaller symbol
// comes before a bigger one, like I before V, that means
// subtract — so I subtract it instead.
impl Solution {
    pub fn roman_to_int(s: String) -> i32 {
        let value = |c: char| match c {
            'I' => 1,
            'V' => 5,
            'X' => 10,
            'L' => 50,
            'C' => 100,
            'D' => 500,
            'M' => 1000,
            _ => 0,
        };
        let mut total = 0;
        let mut prev = 0;
        for c in s.chars().rev() {
            let cur = value(c);
            if cur < prev {
                // like IV = 4, not 6
                total -= cur;
            } else {
                total += cur;
            }
            prev = cur;
        }
        total
    }
}
