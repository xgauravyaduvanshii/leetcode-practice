// LeetCode 20. Valid Parentheses — Easy
// https://leetcode.com/problems/valid-parentheses/
// Submission 2213055422 — Accepted, Rust

// My thinking: opening brackets go on a stack. When I see
// a closing bracket, the top of the stack has to be its
// matching opener — if not, the string is wrong. At the
// end the stack has to be empty, otherwise some bracket
// was never closed.
impl Solution {
    pub fn is_valid(s: String) -> bool {
        let mut stack: Vec<char> = Vec::new();
        for c in s.chars() {
            match c {
                ')' | ']' | '}' => {
                    let open = match c {
                        ')' => '(',
                        ']' => '[',
                        _ => '{',
                    };
                    if stack.pop() != Some(open) {
                        return false;
                    }
                }
                _ => stack.push(c),
            }
        }
        stack.is_empty()
    }
}
