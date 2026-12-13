// LeetCode 3629. Minimum Jumps to Reach End via Prime Teleportation — Medium
// https://leetcode.com/problems/minimum-jumps-to-reach-end-via-prime-teleportation/
// Submission 2207995757 — Accepted, Rust (934/934)
//
// My thinking: same idea as the Python version — breadth-first
// search from index 0 gives the minimum jumps, since every move
// costs one. From any index I can step to i-1 or i+1, and if
// nums[i] is itself a prime p I can teleport to every index j
// whose value is divisible by p. I sieve smallest prime factors
// up to 1e6, then bucket every index j under each distinct prime
// factor of nums[j]. When I first stand on a prime p I visit
// every unvisited index in bucket p and then clear the bucket, so
// each bucket is used at most once and the search stays linear.
// The first time index n-1 is reached, its distance is the answer.
use std::collections::{HashMap, HashSet, VecDeque};

impl Solution {
    pub fn min_jumps(nums: Vec<i32>) -> i32 {
        let n = nums.len();
        if n == 1 {
            return 0;
        }
        let max_val = *nums.iter().max().unwrap() as usize;
        // Smallest prime factor for every value up to max(nums).
        let mut spf: Vec<usize> = (0..=max_val).collect();
        let mut i = 2;
        while i * i <= max_val {
            if spf[i] == i {
                let mut j = i * i;
                while j <= max_val {
                    if spf[j] == j {
                        spf[j] = i;
                    }
                    j += i;
                }
            }
            i += 1;
        }
        // buckets[p] = indices j with nums[j] divisible by prime p.
        let mut buckets: HashMap<i32, Vec<usize>> = HashMap::new();
        for (j, &v) in nums.iter().enumerate() {
            let mut x = v as usize;
            let mut factors: HashSet<i32> = HashSet::new();
            while x > 1 {
                let p = spf[x] as i32;
                factors.insert(p);
                while x % (p as usize) == 0 {
                    x /= p as usize;
                }
            }
            for p in factors {
                buckets.entry(p).or_default().push(j);
            }
        }
        let mut dist = vec![-1i32; n];
        dist[0] = 0;
        let mut queue: VecDeque<usize> = VecDeque::new();
        queue.push_back(0);
        while let Some(idx) = queue.pop_front() {
            let d = dist[idx];
            for nb in [idx.wrapping_sub(1), idx + 1] {
                if nb < n && dist[nb] == -1 {
                    if nb == n - 1 {
                        return d + 1;
                    }
                    dist[nb] = d + 1;
                    queue.push_back(nb);
                }
            }
            // Teleport: nums[idx] itself must be prime.
            let val = nums[idx];
            if val > 1 && spf[val as usize] as i32 == val {
                if let Some(bucket) = buckets.get_mut(&val) {
                    for &j in bucket.iter() {
                        if dist[j] == -1 {
                            if j == n - 1 {
                                return d + 1;
                            }
                            dist[j] = d + 1;
                            queue.push_back(j);
                        }
                    }
                    bucket.clear();
                }
            }
        }
        dist[n - 1]
    }
}
