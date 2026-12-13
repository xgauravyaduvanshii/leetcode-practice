"""Test harness for LeetCode study-50 dispatch 4, 3 Dec 2026.
Problems: 3814, 3815, 3818, 3819, 3820 (Python twins) + TypeScript 3818
via node and Rust 3815 via rustc. Each Python solution is checked
against the real statement samples and a brute-force reference on
>=200 random cases (including edge cases). For 3815 the AuctionSystem
API is driven with random op sequences vs a brute-force dict
reference. For 3820 the BFS distances are verified against a naive
per-node BFS check.
"""
import importlib.util
import random
import subprocess
import sys
import tempfile
import os
from collections import deque
from itertools import combinations

from typing import List  # noqa: E402

def load(mod_name, path):
    spec = importlib.util.spec_from_file_location(mod_name, path)
    m = importlib.util.module_from_spec(spec)
    # LeetCode provides `List` in its prelude; inject it for local testing.
    m.List = List
    spec.loader.exec_module(m)
    return m

BASE = "/home/hatch/workspace/leetcode-practice/medium"
passed = failed = 0

def check(name, got, want):
    global passed, failed
    if got == want:
        passed += 1
    else:
        failed += 1
        print(f"FAIL {name}: got {got!r} want {want!r}")

# ---------------- 3814 maxCapacity ----------------
m3814 = load("s3814", f"{BASE}/3814-maximum-capacity-within-budget.py")
S3814 = m3814.Solution()

def brute3814(costs, capacity, budget):
    n = len(costs)
    ans = 0
    for i in range(n):
        if costs[i] < budget:
            ans = max(ans, capacity[i])
    for i, j in combinations(range(n), 2):
        if costs[i] + costs[j] < budget:
            ans = max(ans, capacity[i] + capacity[j])
    return ans

check("3814 sample1", S3814.maxCapacity([4, 8, 5, 3], [1, 5, 2, 7], 8), 8)
check("3814 sample2", S3814.maxCapacity([3, 5, 7, 4], [2, 4, 3, 6], 7), 6)
check("3814 sample3", S3814.maxCapacity([2, 2, 2], [3, 5, 4], 5), 9)
check("3814 n=1 fits", S3814.maxCapacity([5], [9], 6), 9)
check("3814 n=1 no fit", S3814.maxCapacity([5], [9], 5), 0)
check("3814 pair too dear", S3814.maxCapacity([4, 4], [7, 8], 8), 8)
check("3814 pair exactly budget", S3814.maxCapacity([4, 4], [7, 8], 9), 15)
check("3814 all too dear", S3814.maxCapacity([10, 20], [1, 2], 5), 0)
check("3814 equal costs best pair", S3814.maxCapacity([1, 1, 1], [10, 1, 9], 3), 19)
rng = random.Random(3814)
for t in range(250):
    n = rng.randint(1, 12)
    costs = [rng.randint(1, 10) for _ in range(n)]
    capacity = [rng.randint(1, 10) for _ in range(n)]
    budget = rng.randint(1, 20)
    check(f"3814 rand{t}", S3814.maxCapacity(costs, capacity, budget),
          brute3814(costs, capacity, budget))

# ---------------- 3815 AuctionSystem ----------------
m3815 = load("s3815", f"{BASE}/3815-design-auction-system.py")
A3815 = m3815.AuctionSystem

def brute_highest(bids):
    # bids: dict item -> dict user -> amount; highest amount, tie -> highest userId
    if not bids:
        return -1
    return max(bids.items(), key=lambda kv: (kv[1], kv[0]))[0]

# Statement example 1
a = A3815()
a.addBid(1, 7, 5)
a.addBid(2, 7, 6)
check("3815 sample get1", a.getHighestBidder(7), 2)
a.updateBid(1, 7, 8)
check("3815 sample get2", a.getHighestBidder(7), 1)
a.removeBid(2, 7)
check("3815 sample get3", a.getHighestBidder(7), 1)
check("3815 sample get empty", a.getHighestBidder(3), -1)

# Tie-break: same amount -> highest userId
a2 = A3815()
a2.addBid(3, 1, 10)
a2.addBid(5, 1, 10)
check("3815 tie highest user", a2.getHighestBidder(1), 5)
a2.addBid(5, 1, 4)  # re-add replaces
check("3815 re-add replaces", a2.getHighestBidder(1), 3)
a2.removeBid(3, 1)
check("3815 after remove", a2.getHighestBidder(1), 5)
a2.removeBid(5, 1)
check("3815 emptied", a2.getHighestBidder(1), -1)
check("3815 never seen", a2.getHighestBidder(99), -1)

rng = random.Random(3815)
for t in range(250):
    sys3815 = A3815()
    ref = {}  # item -> {user: amount}
    nops = rng.randint(1, 60)
    for _ in range(nops):
        item = rng.randint(1, 4)
        user = rng.randint(1, 6)
        op = rng.random()
        if op < 0.45:
            amt = rng.randint(1, 20)
            sys3815.addBid(user, item, amt)
            ref.setdefault(item, {})[user] = amt
        elif op < 0.65:
            if item in ref and user in ref[item]:
                amt = rng.randint(1, 20)
                sys3815.updateBid(user, item, amt)
                ref[item][user] = amt
        elif op < 0.8:
            if item in ref and user in ref[item]:
                sys3815.removeBid(user, item)
                del ref[item][user]
        else:
            want = brute_highest(ref.get(item, {}))
            check(f"3815 rand{t} get item{item}", sys3815.getHighestBidder(item), want)
    # final sweep over all items
    for item in range(1, 5):
        check(f"3815 rand{t} final item{item}", sys3815.getHighestBidder(item),
              brute_highest(ref.get(item, {})))

# ---------------- 3818 minimumPrefixLength ----------------
m3818 = load("s3818", f"{BASE}/3818-minimum-prefix-removal-to-make-array-strictly-increasing.py")
S3818 = m3818.Solution()

def brute3818(nums):
    for k in range(len(nums)):
        rest = nums[k:]
        if all(rest[i] < rest[i + 1] for i in range(len(rest) - 1)):
            return k
    return len(nums) - 1

check("3818 sample1", S3818.minimumPrefixLength([1, -1, 2, 3, 3, 4, 5]), 4)
check("3818 sample2", S3818.minimumPrefixLength([4, 3, -2, -5]), 3)
check("3818 sample3", S3818.minimumPrefixLength([1, 2, 3, 4]), 0)
check("3818 n=1", S3818.minimumPrefixLength([7]), 0)
check("3818 all equal", S3818.minimumPrefixLength([5, 5, 5, 5]), 3)
check("3818 decreasing", S3818.minimumPrefixLength([5, 4, 3, 2, 1]), 4)
check("3818 dup at end", S3818.minimumPrefixLength([1, 2, 3, 3]), 3)
check("3818 dup at start", S3818.minimumPrefixLength([1, 1, 2, 3]), 1)
check("3818 negatives", S3818.minimumPrefixLength([-5, -4, -3]), 0)
rng = random.Random(3818)
for t in range(250):
    n = rng.randint(1, 12)
    nums = [rng.randint(-3, 5) for _ in range(n)]
    check(f"3818 rand{t}", S3818.minimumPrefixLength(list(nums)), brute3818(nums))

# ---------------- 3819 rotateElements ----------------
m3819 = load("s3819", f"{BASE}/3819-rotate-non-negative-elements.py")
S3819 = m3819.Solution()

def brute3819(nums, k):
    vals = [x for x in nums if x >= 0]
    m = len(vals)
    if m:
        k %= m
        vals = vals[k:] + vals[:k]
    out = []
    it = iter(vals)
    for x in nums:
        out.append(next(it) if x >= 0 else x)
    return out

check("3819 sample1", S3819.rotateElements([1, -2, 3, -4], 3), [3, -2, 1, -4])
check("3819 sample2", S3819.rotateElements([-3, -2, 7], 1), [-3, -2, 7])
check("3819 sample3", S3819.rotateElements([5, 4, -9, 6], 2), [6, 5, -9, 4])
check("3819 k=0", S3819.rotateElements([1, -1, 2], 0), [1, -1, 2])
check("3819 all neg", S3819.rotateElements([-1, -2, -3], 5), [-1, -2, -3])
check("3819 all nonneg k=len", S3819.rotateElements([1, 2, 3], 3), [1, 2, 3])
check("3819 zeros count", S3819.rotateElements([0, -1, 0], 1), [0, -1, 0])
check("3819 k huge", S3819.rotateElements([1, 2, -5, 3], 100), [2, 3, -5, 1])
rng = random.Random(3819)
for t in range(250):
    n = rng.randint(1, 12)
    nums = [rng.randint(-5, 9) for _ in range(n)]
    k = rng.randint(0, 20)
    check(f"3819 rand{t}", S3819.rotateElements(list(nums), k), brute3819(nums, k))

# ---------------- 3820 specialNodes ----------------
m3820 = load("s3820", f"{BASE}/3820-pythagorean-distance-nodes-in-a-tree.py")
S3820 = m3820.Solution()

def naive3820(n, edges, x, y, z):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    def dist_from(src):
        d = [-1] * n
        d[src] = 0
        dq = deque([src])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = d[u] + 1
                    dq.append(w)
        return d
    # naive: BFS from EVERY node to the three targets independently
    ans = 0
    for u in range(n):
        du = dist_from(u)
        a, b, c = sorted((du[x], du[y], du[z]))
        if a * a + b * b == c * c:
            ans += 1
    return ans

check("3820 sample1", S3820.specialNodes(4, [[0, 1], [0, 2], [0, 3]], 1, 2, 3), 3)
check("3820 sample2", S3820.specialNodes(4, [[0, 1], [1, 2], [2, 3]], 0, 3, 2), 0)
check("3820 sample3", S3820.specialNodes(4, [[0, 1], [1, 2], [1, 3]], 1, 3, 0), 1)
check("3820 star n=4", S3820.specialNodes(4, [[0, 1], [0, 2], [0, 3]], 0, 1, 2), 1)
check("3820 chain n=5", S3820.specialNodes(5, [[0, 1], [1, 2], [2, 3], [3, 4]], 0, 2, 4), 1)
rng = random.Random(3820)
for t in range(250):
    n = rng.randint(4, 12)
    edges = []
    for v in range(1, n):
        edges.append([rng.randint(0, v - 1), v])
    x, y, z = rng.sample(range(n), 3)
    check(f"3820 rand{t}", S3820.specialNodes(n, edges, x, y, z),
          naive3820(n, edges, x, y, z))

print(f"PYTHON: {passed} passed, {failed} failed")

# ---------------- TypeScript 3818 via node ----------------
ts_src = open(f"{BASE}/3818-minimum-prefix-removal-to-make-array-strictly-increasing.ts").read()
ts_body = ts_src.split("function minimumPrefixLength", 1)[1]
ts_driver = (
    "function minimumPrefixLength" + ts_body +
    "\nconst cases = [[[1,-1,2,3,3,4,5],4],[[4,3,-2,-5],3],[[1,2,3,4],0],[[7],0],"
    "[[5,5,5,5],3],[[5,4,3,2,1],4],[[1,2,3,3],3],[[1,1,2,3],1]];\n"
    "let ok = 0;\n"
    "for (const [nums, want] of cases) { if (minimumPrefixLength(nums) === want) ok++; "
    "else console.log('TS FAIL', nums, minimumPrefixLength(nums), want); }\n"
    "console.log('TS3818: ' + ok + '/' + cases.length);\n"
)
with tempfile.NamedTemporaryFile("w", suffix=".ts", delete=False, dir="/tmp") as f:
    f.write(ts_driver)
    ts_path = f.name
r = subprocess.run(["node", ts_path], capture_output=True, text=True, timeout=60)
print(r.stdout.strip())
if r.stderr.strip():
    print("TS stderr:", r.stderr.strip()[:500])
os.unlink(ts_path)

# ---------------- Rust 3815 via rustc ----------------
rs_src = open(f"{BASE}/3815-design-auction-system.rs").read()
# Strip the header comment lines (they are fine for rustc, but the
# driver is appended to the whole file as-is).
rs_driver = rs_src + """
fn brute_highest(bids: &HashMap<i32, i32>) -> i32 {
    if bids.is_empty() { return -1; }
    let mut best: Option<(i32, i32)> = None; // (amount, user)
    for (&u, &a) in bids.iter() {
        let cand = (a, u);
        if best.map_or(true, |b| cand > b) { best = Some(cand); }
    }
    best.unwrap().1
}

fn main() {
    let mut passed = 0;
    let mut total = 0;
    // statement example
    let mut a = AuctionSystem::new();
    a.add_bid(1, 7, 5);
    a.add_bid(2, 7, 6);
    total += 1; if a.get_highest_bidder(7) == 2 { passed += 1; } else { println!("RS FAIL sample1"); }
    a.update_bid(1, 7, 8);
    total += 1; if a.get_highest_bidder(7) == 1 { passed += 1; } else { println!("RS FAIL sample2"); }
    a.remove_bid(2, 7);
    total += 1; if a.get_highest_bidder(7) == 1 { passed += 1; } else { println!("RS FAIL sample3"); }
    total += 1; if a.get_highest_bidder(3) == -1 { passed += 1; } else { println!("RS FAIL sample4"); }
    // deterministic LCG random op sequences vs brute force
    let mut state: u64 = 3815;
    let mut next = move || { state = state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407); (state >> 33) as i32 };
    for _ in 0..200 {
        let mut sys = AuctionSystem::new();
        let mut refmap: HashMap<i32, HashMap<i32, i32>> = HashMap::new();
        let nops = (next().abs() % 60) + 1;
        for _ in 0..nops {
            let item = (next().abs() % 4) + 1;
            let user = (next().abs() % 6) + 1;
            let op = next().abs() % 100;
            if op < 45 {
                let amt = (next().abs() % 20) + 1;
                sys.add_bid(user, item, amt);
                refmap.entry(item).or_insert_with(HashMap::new).insert(user, amt);
            } else if op < 65 {
                if refmap.get(&item).map_or(false, |m| m.contains_key(&user)) {
                    let amt = (next().abs() % 20) + 1;
                    sys.update_bid(user, item, amt);
                    refmap.get_mut(&item).unwrap().insert(user, amt);
                }
            } else if op < 80 {
                if refmap.get(&item).map_or(false, |m| m.contains_key(&user)) {
                    sys.remove_bid(user, item);
                    refmap.get_mut(&item).unwrap().remove(&user);
                }
            } else {
                let want = match refmap.get(&item) { Some(m) => brute_highest(m), None => -1 };
                total += 1;
                if sys.get_highest_bidder(item) == want { passed += 1; }
                else { println!("RS FAIL rand item {} want {}", item, want); }
            }
        }
        for item in 1..=4 {
            let want = match refmap.get(&item) { Some(m) => brute_highest(m), None => -1 };
            total += 1;
            if sys.get_highest_bidder(item) == want { passed += 1; }
            else { println!("RS FAIL final item {} want {}", item, want); }
        }
    }
    println!("RS3815: {}/{}", passed, total);
}
"""
with tempfile.NamedTemporaryFile("w", suffix=".rs", delete=False, dir="/tmp") as f:
    f.write(rs_driver)
    rs_path = f.name
bin_path = rs_path + ".bin"
r = subprocess.run(["/home/hatch/.cargo/bin/rustc", "-O", rs_path, "-o", bin_path],
                   capture_output=True, text=True, timeout=180)
if r.returncode != 0:
    print("RS COMPILE FAIL:", r.stderr[:2000])
else:
    r2 = subprocess.run([bin_path], capture_output=True, text=True, timeout=60)
    print(r2.stdout.strip())
    if r2.stderr.strip():
        print("RS stderr:", r2.stderr.strip()[:500])
    os.unlink(bin_path)
os.unlink(rs_path)

print(f"TOTAL PYTHON: {passed} passed, {failed} failed")
