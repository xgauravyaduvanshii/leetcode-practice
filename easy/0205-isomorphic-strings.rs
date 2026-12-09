// LeetCode 205. Isomorphic Strings — Easy
// https://leetcode.com/problems/isomorphic-strings/
// Submission 2213115245 — Accepted, Rust

// My thinking: the mapping has to work both ways — one
// letter in s can only map to one letter in t, and one
// letter in t can only come from one letter in s. So
// I keep two maps and check both directions as I walk
// through the two strings together.
impl Solution {
    pub fn is_isomorphic(s: String, t: String) -> bool {
        let mut map_s: std::collections::HashMap<u8, u8> = std::collections::HashMap::new();
        let mut map_t: std::collections::HashMap<u8, u8> = std::collections::HashMap::new();
        for (&a, &b) in s.as_bytes().iter().zip(t.as_bytes().iter()) {
            if let Some(&mapped) = map_s.get(&a) {
                if mapped != b {
                    return false;
                }
            }
            if let Some(&mapped) = map_t.get(&b) {
                if mapped != a {
                    return false;
                }
            }
            map_s.insert(a, b);
            map_t.insert(b, a);
        }
        true
    }
}
