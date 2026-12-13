// LeetCode 3849. Maximum Bitwise XOR After Rearrangement — Medium
// https://leetcode.com/problems/maximum-bitwise-xor-after-rearrangement/
// Submission 2208733715 — Accepted, Rust (1019/1019)
//
// My thinking: I can rearrange t freely, so at each position I may
// place either a 0 or a 1 from t, as long as I do not use more of
// either than t contains. The XOR result is a binary number, so its
// leftmost bit matters most: I decide the bits from left to right
// and always take a 1 in the result when I can. A 1 in the XOR at
// some position needs the opposite bit from s at that position, so
// whenever an opposite bit is still unused in t I place it and
// write 1; otherwise I am forced to place the same bit as s and
// write 0. Greedy from the most significant bit is optimal because
// no choice later can outweigh a 1 placed earlier.
impl Solution {
    pub fn maximum_xor(s: String, t: String) -> String {
        let mut ones = t.bytes().filter(|&b| b == b'1').count();
        let mut zeros = t.len() - ones;
        let mut out = String::with_capacity(s.len());
        for ch in s.bytes() {
            if ch == b'0' {
                if ones > 0 {
                    out.push('1');
                    ones -= 1;
                } else {
                    out.push('0');
                    zeros -= 1;
                }
            } else if zeros > 0 {
                out.push('1');
                zeros -= 1;
            } else {
                out.push('0');
                ones -= 1;
            }
        }
        out
    }
}
