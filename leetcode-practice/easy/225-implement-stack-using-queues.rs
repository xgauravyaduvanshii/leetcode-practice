// LeetCode 225. Implement Stack using Queues — Easy
// https://leetcode.com/problems/implement-stack-using-queues/
// Submission 2213119233 — Accepted, Rust

// My thinking: a queue gives out the oldest item
// first, but a stack needs the newest. So before
// taking anything out, I move every older item to
// the back of the queue — the newest one ends up
// in front, ready to pop.
use std::collections::VecDeque;
struct MyStack {
    queue: VecDeque<i32>,
}

impl MyStack {
    fn new() -> Self {
        MyStack { queue: VecDeque::new() }
    }

    fn push(&mut self, x: i32) {
        self.queue.push_back(x);
    }

    fn pop(&mut self) -> i32 {
        for _ in 0..self.queue.len().saturating_sub(1) {
            let v = self.queue.pop_front().unwrap();
            self.queue.push_back(v);
        }
        self.queue.pop_front().unwrap()
    }

    fn top(&mut self) -> i32 {
        let v = self.pop();
        self.queue.push_back(v);
        v
    }

    fn empty(&self) -> bool {
        self.queue.is_empty()
    }
}
