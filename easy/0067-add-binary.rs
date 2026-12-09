// LeetCode 67. Add Binary — Easy
// https://leetcode.com/problems/add-binary/
// Submission 2213071797 — Accepted, Rust

// My thinking: I add the two strings digit by digit from
// the right, keeping a carry — exactly like adding on
// paper. The strings can be long, so I never convert
// the whole thing to a number.
impl Solution {
    pub fn add_binary(a: String, b: String) -> String {
        let ab = a.as_bytes();
        let bb = b.as_bytes();
        let mut i = ab.len() as i32 - 1;
        let mut j = bb.len() as i32 - 1;
        let mut carry = 0;
        let mut out: Vec<u8> = Vec::new();
        while i >= 0 || j >= 0 || carry > 0 {
            let mut sum = carry;
            if i >= 0 {
                sum += (ab[i as usize] - b'0') as i32;
                i -= 1;
            }
            if j >= 0 {
                sum += (bb[j as usize] - b'0') as i32;
                j -= 1;
            }
            out.push(b'0' + (sum % 2) as u8);
            carry = sum / 2;
        }
        out.reverse();
        String::from_utf8(out).unwrap()
    }
}
