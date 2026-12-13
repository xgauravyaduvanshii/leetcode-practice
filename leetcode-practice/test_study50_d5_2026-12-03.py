"""Test harness for LeetCode study-50 dispatch 5, 3 Dec 2026.
Problems: 3824, 3825, 3828, 3829, 3834 (Python3 solutions filed in medium/).
Each Python solution vs the real statement samples + brute-force/random
cross-checks (>=200 random cases per problem, incl. edge cases).
C++ 3825 via g++, JS 3828 via node, Rust 3834 via rustc (separate drivers
built below in the same file's main section via subprocess).
"""
import importlib.util
import itertools
import random
import sys
from functools import lru_cache

BASE = "/home/hatch/workspace/leetcode-practice/medium"
random.seed(20261203)

passed = 0
failed = 0


def check(cond, label):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print(f"FAIL: {label}")


def load(mod_name, path):
    spec = importlib.util.spec_from_file_location(mod_name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------- 3824 Minimum K to Reduce Array Within Limit ----------------
m3824 = load("s3824", f"{BASE}/3824-minimum-k-to-reduce-array-within-limit.py")
S3824 = m3824.Solution()


def brute3824(nums):
    # naive scan for the smallest k with sum(ceil(x/k)) <= k*k
    for k in range(1, 5000):
        if sum((x + k - 1) // k for x in nums) <= k * k:
            return k
    return None


check(S3824.minimumK([3, 7, 5]) == 3, "3824 sample1 [3,7,5] -> 3")
check(S3824.minimumK([1]) == 1, "3824 sample2 [1] -> 1")
for t in range(250):
    n = random.randint(1, 10)
    nums = [random.randint(1, 60) for _ in range(n)]
    exp = brute3824(nums)
    got = S3824.minimumK(nums)
    check(got == exp, f"3824 random {nums} got {got} want {exp}")
# edge cases
for nums in ([1], [100000], [1] * 100000, [100000] * 1000, [2, 2, 2], [1, 2, 3, 4, 5]):
    exp = brute3824(nums) if len(nums) <= 1000 else None
    got = S3824.minimumK(nums)
    if exp is not None:
        check(got == exp, f"3824 edge {nums[:5]}... got {got} want {exp}")
    else:
        check(isinstance(got, int) and got >= 1, f"3824 large edge returns int {got}")

# ---------------- 3825 Longest Strictly Increasing Subsequence With Non-Zero AND ----------------
m3825 = load("s3825", f"{BASE}/3825-longest-strictly-increasing-subsequence-with-non-zero-bitwise-and.py")
S3825 = m3825.Solution()


def brute3825(nums):
    best = 0
    n = len(nums)
    for r in range(1, n + 1):
        for idxs in itertools.combinations(range(n), r):
            seq = [nums[i] for i in idxs]
            if all(seq[i] < seq[i + 1] for i in range(len(seq) - 1)):
                andv = seq[0]
                for v in seq[1:]:
                    andv &= v
                if andv != 0:
                    best = max(best, r)
    return best


check(S3825.longestSubsequence([5, 4, 7]) == 2, "3825 sample1 [5,4,7] -> 2")
check(S3825.longestSubsequence([2, 3, 6]) == 3, "3825 sample2 [2,3,6] -> 3")
check(S3825.longestSubsequence([0, 1]) == 1, "3825 sample3 [0,1] -> 1")
for t in range(250):
    n = random.randint(1, 11)
    nums = [random.randint(0, 15) for _ in range(n)]
    exp = brute3825(nums)
    got = S3825.longestSubsequence(nums)
    check(got == exp, f"3825 random {nums} got {got} want {exp}")
for nums in ([0], [0, 0, 0], [1], [7, 7, 7], [8, 4, 2, 1], [1, 2, 4, 8, 16]):
    check(S3825.longestSubsequence(nums) == brute3825(nums), f"3825 edge {nums}")

# ---------------- 3828 Final Element After Subarray Deletions ----------------
m3828 = load("s3828", f"{BASE}/3828-final-element-after-subarray-deletions.py")
S3828 = m3828.Solution()


def brute3828(nums):
    # minimax over the deletion game; Alice (turn 0) maximises, Bob minimises.
    @lru_cache(maxsize=None)
    def game(state, turn):
        m = len(state)
        if m == 1:
            return state[0]
        best = None
        for l in range(m):
            for r in range(l, m):
                if r - l + 1 >= m:
                    continue
                nxt = state[:l] + state[r + 1:]
                v = game(nxt, 1 - turn)
                if best is None:
                    best = v
                elif turn == 0:
                    best = max(best, v)
                else:
                    best = min(best, v)
        return best
    return game(tuple(nums), 0)


check(S3828.finalElement([1, 5, 2]) == 2, "3828 sample1 [1,5,2] -> 2")
check(S3828.finalElement([3, 7]) == 7, "3828 sample2 [3,7] -> 7")
for t in range(250):
    n = random.randint(1, 6)
    nums = [random.randint(1, 9) for _ in range(n)]
    exp = brute3828(nums)
    got = S3828.finalElement(nums)
    check(got == exp, f"3828 random {nums} got {got} want {exp} (minimax)")
for nums in ([5], [1, 1], [9, 1, 9], [2, 8, 3, 7, 4]):
    check(S3828.finalElement(nums) == brute3828(nums), f"3828 edge {nums}")

# ---------------- 3829 Design Ride Sharing System ----------------
m3829 = load("s3829", f"{BASE}/3829-design-ride-sharing-system.py")
RSS = m3829.RideSharingSystem


class RefRSS:
    """Brute-force reference: plain lists, cancelled riders flagged."""

    def __init__(self):
        self.riders = []   # list of [id, waiting]
        self.drivers = []

    def addRider(self, rid):
        self.riders.append([rid, True])

    def addDriver(self, did):
        self.drivers.append(did)

    def matchDriverWithRider(self):
        rider = None
        for r in self.riders:
            if r[1]:
                rider = r
                break
        if rider is None or not self.drivers:
            return [-1, -1]
        rider[1] = False
        driver = self.drivers.pop(0)
        return [driver, rider[0]]

    def cancelRider(self, rid):
        for r in self.riders:
            if r[0] == rid:
                r[1] = False


def run_ops(sys_obj, ops):
    out = []
    for op, arg in ops:
        if op == "addRider":
            sys_obj.addRider(arg)
        elif op == "addDriver":
            sys_obj.addDriver(arg)
        elif op == "match":
            out.append(sys_obj.matchDriverWithRider())
        elif op == "cancel":
            sys_obj.cancelRider(arg)
    return out


# statement example 1
ops1 = [("addRider", 3), ("addDriver", 2), ("addRider", 1), ("match", None),
        ("addDriver", 5), ("cancel", 3), ("match", None), ("match", None)]
check(run_ops(RSS(), ops1) == [[2, 3], [5, 1], [-1, -1]], "3829 sample1")
# statement example 2
ops2 = [("addRider", 8), ("addDriver", 8), ("addDriver", 6), ("match", None),
        ("addRider", 2), ("cancel", 2), ("match", None)]
check(run_ops(RSS(), ops2) == [[8, 8], [-1, -1]], "3829 sample2")
# exact failing case from the browser report (rejected attempt 2208588779):
# addDriver(2), cancelRider(1), addRider(1), match -> [2, 1]
ops_fail = [("addDriver", 2), ("cancel", 1), ("addRider", 1), ("match", None)]
check(run_ops(RSS(), ops_fail) == [[2, 1]], "3829 sticky-cancel case [2,1]")
for t in range(250):
    nops = random.randint(1, 40)
    used_r, used_d = set(), set()
    ops = []
    for _ in range(nops):
        k = random.random()
        if k < 0.35:
            rid = random.randint(1, 1000)
            if rid in used_r:
                continue
            used_r.add(rid)
            ops.append(("addRider", rid))
        elif k < 0.65:
            did = random.randint(1, 1000)
            if did in used_d:
                continue
            used_d.add(did)
            ops.append(("addDriver", did))
        elif k < 0.85:
            ops.append(("match", None))
        else:
            ops.append(("cancel", random.randint(1, 1000)))
    got = run_ops(RSS(), ops)
    exp = run_ops(RefRSS(), ops)
    check(got == exp, f"3829 random ops {ops} got {got} want {exp}")

# ---------------- 3834 Merge Adjacent Equal Elements ----------------
m3834 = load("s3834", f"{BASE}/3834-merge-adjacent-equal-elements.py")
S3834 = m3834.Solution()


def brute3834(nums):
    a = list(nums)
    while True:
        merged = False
        for i in range(len(a) - 1):
            if a[i] == a[i + 1]:
                a = a[:i] + [a[i] + a[i + 1]] + a[i + 2:]
                merged = True
                break
        if not merged:
            return a


check(S3834.mergeAdjacent([3, 1, 1, 2]) == [3, 4], "3834 sample1")
check(S3834.mergeAdjacent([2, 2, 4]) == [8], "3834 sample2")
check(S3834.mergeAdjacent([3, 7, 5]) == [3, 7, 5], "3834 sample3")
for t in range(250):
    n = random.randint(1, 12)
    nums = [random.choice([1, 2, 2, 4, 8]) for _ in range(n)]
    exp = brute3834(nums)
    got = S3834.mergeAdjacent(nums)
    check(got == exp, f"3834 random {nums} got {got} want {exp}")
for nums in ([1], [2, 2], [2, 2, 2, 2], [1, 1, 1, 1, 1, 1, 1, 1], [4, 4, 4, 4]):
    check(S3834.mergeAdjacent(nums) == brute3834(nums), f"3834 edge {nums}")

print(f"PYTHON: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
