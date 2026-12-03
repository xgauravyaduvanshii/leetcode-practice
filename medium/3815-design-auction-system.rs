// LeetCode 3815. Design Auction System — Medium
// https://leetcode.com/problems/design-auction-system/
// Submission 2208575145 — Accepted, Rust (509/509)
//
// My thinking: each item keeps a map of its current bids plus a max
// heap of (bid, user) pairs, so the highest bidder is at the top of
// the heap — ties break toward the higher user id because the heap
// orders by bid first, then by user id. Updates and re-adds just push
// a fresh entry, leaving stale entries behind; when I read the top I
// lazily discard any entry that no longer matches the map, which
// keeps every operation at heap cost and getHighestBidder correct
// even after updates and removals.
use std::collections::{BinaryHeap, HashMap};

struct AuctionSystem {
    bids: HashMap<i32, HashMap<i32, i32>>,
    heaps: HashMap<i32, BinaryHeap<(i32, i32)>>,
}

impl AuctionSystem {
    fn new() -> Self {
        AuctionSystem {
            bids: HashMap::new(),
            heaps: HashMap::new(),
        }
    }

    fn add_bid(&mut self, user_id: i32, item_id: i32, bid_amount: i32) {
        self.bids.entry(item_id).or_insert_with(HashMap::new).insert(user_id, bid_amount);
        self.heaps.entry(item_id).or_insert_with(BinaryHeap::new).push((bid_amount, user_id));
    }

    fn update_bid(&mut self, user_id: i32, item_id: i32, new_amount: i32) {
        self.bids.entry(item_id).or_insert_with(HashMap::new).insert(user_id, new_amount);
        self.heaps.entry(item_id).or_insert_with(BinaryHeap::new).push((new_amount, user_id));
    }

    fn remove_bid(&mut self, user_id: i32, item_id: i32) {
        if let Some(m) = self.bids.get_mut(&item_id) {
            m.remove(&user_id);
        }
    }

    fn get_highest_bidder(&mut self, item_id: i32) -> i32 {
        let Some(heap) = self.heaps.get_mut(&item_id) else { return -1; };
        let bids = match self.bids.get(&item_id) {
            Some(m) => m,
            None => return -1,
        };
        while let Some(&(amt, uid)) = heap.peek() {
            if bids.get(&uid) == Some(&amt) {
                return uid;
            }
            heap.pop();
        }
        -1
    }
}
