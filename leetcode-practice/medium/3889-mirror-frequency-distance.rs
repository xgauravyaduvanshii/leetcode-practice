// LeetCode 3889. Mirror Frequency Distance — Medium
// https://leetcode.com/problems/mirror-frequency-distance/
// Submission 2208869007 — Accepted, Rust (1000/1000)
//
// My thinking: same idea as the Python version — a character
// and its mirror are a fixed pair (a with z, b with y, ...,
// 0 with 9, 1 with 8, ...), giving 13 letter pairs and 5
// digit pairs, and no character mirrors itself. I count how
// often each byte appears once, then add the absolute
// difference of the two frequencies for each pair, counting
// each pair only once. O(n) time, O(1) extra space.
impl Solution {
    pub fn mirror_frequency(s: String) -> i32 {
        let mut freq = [0i32; 128];
        for b in s.bytes() {
            freq[b as usize] += 1;
        }
        let mut total = 0i32;
        for i in 0..13u8 {
            let c = b'a' + i;
            let m = b'z' - i;
            total += (freq[c as usize] - freq[m as usize]).abs();
        }
        for i in 0..5u8 {
            let c = b'0' + i;
            let m = b'9' - i;
            total += (freq[c as usize] - freq[m as usize]).abs();
        }
        total
    }
}
