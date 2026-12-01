// LeetCode 3372. Maximize the Number of Target Nodes After Connecting Trees I — Medium
// https://leetcode.com/problems/maximize-the-number-of-target-nodes-after-connecting-trees-i/
// Submission 2207261693 — Accepted, Rust (817/817)
//
// My thinking:
// Same idea as the Python version. Connecting a node i of tree 1 to a
// node j of tree 2 adds one edge, so every tree-2 node within distance
// k - 1 of j becomes target to i, on top of the tree-1 nodes already
// within distance k of i. The best j is the same for every i, so I
// count, for each node of each tree, how many nodes lie within a given
// distance (a breadth-first search cut off at the limit), take the
// largest count in tree 2 at limit k - 1, and add it to each tree-1
// count at limit k. When k is 0 the second tree contributes nothing,
// since even the connecting edge is too far.
use std::collections::VecDeque;

impl Solution {
    pub fn max_target_nodes(edges1: Vec<Vec<i32>>, edges2: Vec<Vec<i32>>, k: i32) -> Vec<i32> {
        fn build(edges: &[Vec<i32>]) -> Vec<Vec<usize>> {
            let n = edges.len() + 1;
            let mut adj = vec![Vec::new(); n];
            for e in edges {
                let (a, b) = (e[0] as usize, e[1] as usize);
                adj[a].push(b);
                adj[b].push(a);
            }
            adj
        }

        fn counts_within(adj: &[Vec<usize>], limit: i32) -> Vec<i32> {
            // How many nodes lie within `limit` edges of each start node.
            let mut out = Vec::with_capacity(adj.len());
            for s in 0..adj.len() {
                if limit < 0 {
                    out.push(0);
                    continue;
                }
                let mut seen = vec![false; adj.len()];
                seen[s] = true;
                let mut q = VecDeque::from([s]);
                let mut dist = 0;
                let mut count = 1;
                while !q.is_empty() && dist < limit {
                    for _ in 0..q.len() {
                        let u = q.pop_front().unwrap();
                        for &v in &adj[u] {
                            if !seen[v] {
                                seen[v] = true;
                                q.push_back(v);
                                count += 1;
                            }
                        }
                    }
                    dist += 1;
                }
                out.push(count);
            }
            out
        }

        let c1 = counts_within(&build(&edges1), k);
        let c2 = counts_within(&build(&edges2), k - 1);
        let best2 = c2.iter().max().copied().unwrap_or(0);
        c1.iter().map(|&c| c + best2).collect()
    }
}
