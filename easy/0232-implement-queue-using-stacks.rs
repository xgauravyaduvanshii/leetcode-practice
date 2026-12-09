// LeetCode 232. Implement Queue using Stacks — Easy
// https://leetcode.com/problems/implement-queue-using-stacks/
// Submission 2213122913 — Accepted, Rust

// My thinking: two stacks. New items go on the first
// stack. When I need to take something out (or peek),
// I pour the first stack into the second one — that
// flips the order, so the oldest item ends up on top,
// exactly like a queue. I only pour when the second
// stack is empty, so each item moves at most twice.
struct MyQueue {
    in_stack: Vec<i32>,
    out_stack: Vec<i32>,
}

impl MyQueue {
    fn new() -> Self {
        MyQueue { in_stack: Vec::new(), out_stack: Vec::new() }
    }

    fn push(&mut self, x: i32) {
        self.in_stack.push(x);
    }

    fn pop(&mut self) -> i32 {
        self.move_items();
        self.out_stack.pop().unwrap()
    }

    fn peek(&mut self) -> i32 {
        self.move_items();
        *self.out_stack.last().unwrap()
    }

    fn empty(&self) -> bool {
        self.in_stack.is_empty() && self.out_stack.is_empty()
    }

    fn move_items(&mut self) {
        if self.out_stack.is_empty() {
            while let Some(x) = self.in_stack.pop() {
                self.out_stack.push(x);
            }
        }
    }
}
