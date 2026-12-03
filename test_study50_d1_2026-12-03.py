"""Test harness — LeetCode study-50, dispatch 1, 3 Dec 2026.
Filed Python solutions vs real statement samples + brute-force/random
cross-checks (>=200 random cases per problem, incl. edge cases).
TS 3781 tested via node (types stripped); Rust 3780 via rustc if present.
C#/Kotlin/Java: no VM toolchain — verified by judge Accepted verdicts
+ code review against the tested Python twin.
"""
import importlib.util
import itertools
import random
import sys

BASE = "/home/hatch/workspace/leetcode-practice/medium"
passed = failed = 0


def check(name, got, want):
    global passed, failed
    if got == want:
        passed += 1
    else:
        failed += 1
        print(f"FAIL {name}: got {got!r}, want {want!r}")


def load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, f"{BASE}/{fname}")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.Solution()


# ---------------- 3780 ----------------
S3780 = load("3780-maximum-sum-of-three-numbers-divisible-by-three.py", "s3780")


def brute3780(nums):
    best = 0
    for a, b, c in itertools.combinations(nums, 3):
        if (a + b + c) % 3 == 0:
            best = max(best, a + b + c)
    return best


check("3780 sample1", S3780.maximumSum([4, 2, 3, 1]), 9)
check("3780 sample2", S3780.maximumSum([2, 1, 5]), 0)
check("3780 all-zero-rem", S3780.maximumSum([3, 6, 9, 12]), 27)
check("3780 mixed-only", S3780.maximumSum([1, 2, 3]), 6)
check("3780 n=3 no-triple", S3780.maximumSum([1, 1, 1]), 3)
rng = random.Random(3780)
for t in range(250):
    n = rng.randint(3, 12)
    nums = [rng.randint(1, 10 ** 5) for _ in range(n)]
    check(f"3780 rand{t}", S3780.maximumSum(nums), brute3780(nums))

# ---------------- 3781 ----------------
S3781 = load("3781-maximum-score-after-binary-swaps.py", "s3781")


def brute3781(nums, s):
    # BFS over reachable strings (1s only slide left); maximise score.
    best = 0
    seen = {s}
    stack = [s]
    while stack:
        cur = stack.pop()
        best = max(best, sum(nums[i] for i, ch in enumerate(cur) if ch == "1"))
        for i in range(len(cur) - 1):
            if cur[i] == "0" and cur[i + 1] == "1":
                nxt = cur[:i] + "10" + cur[i + 2:]
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
    return best


check("3781 sample1", S3781.maximumScore([2, 1, 5, 2, 3], "01010"), 7)
check("3781 sample2", S3781.maximumScore([4, 7, 2, 9], "0000"), 0)
check("3781 all-ones", S3781.maximumScore([5, 4, 3], "111"), 12)
check("3781 one-at-end", S3781.maximumScore([1, 100, 2], "001"), 100)
check("3781 n=1", S3781.maximumScore([7], "1"), 7)
for t in range(250):
    n = rng.randint(1, 8)
    nums = [rng.randint(1, 10 ** 9) for _ in range(n)]
    s = "".join(rng.choice("01") for _ in range(n))
    check(f"3781 rand{t}", S3781.maximumScore(nums, s), brute3781(nums, s))

# ---------------- 3784 ----------------
S3784 = load("3784-minimum-deletion-cost-to-make-all-characters-equal.py", "s3784")


def brute3784(s, cost):
    n = len(s)
    best = None
    for mask in range(1, 1 << n):  # keep a non-empty subset
        kept = [s[i] for i in range(n) if mask >> i & 1]
        if len(set(kept)) == 1:
            c = sum(cost[i] for i in range(n) if not (mask >> i & 1))
            best = c if best is None else min(best, c)
    return best


check("3784 sample1", S3784.minCost("aabaac", [1, 2, 3, 4, 1, 10]), 11)
check("3784 sample2", S3784.minCost("abc", [10, 5, 8]), 13)
check("3784 sample3", S3784.minCost("zzzzz", [67, 67, 67, 67, 67]), 0)
check("3784 n=1", S3784.minCost("q", [5]), 0)
check("3784 two-same", S3784.minCost("aa", [3, 9]), 0)
for t in range(250):
    n = rng.randint(1, 10)
    s = "".join(rng.choice("abc") for _ in range(n))
    cost = [rng.randint(1, 10 ** 9) for _ in range(n)]
    check(f"3784 rand{t}", S3784.minCost(s, cost), brute3784(s, cost))

# ---------------- 3788 ----------------
S3788 = load("3788-maximum-score-of-a-split.py", "s3788")


def brute3788(nums):
    best = None
    for i in range(len(nums) - 1):
        score = sum(nums[:i + 1]) - min(nums[i + 1:])
        best = score if best is None else max(best, score)
    return best


check("3788 sample1", S3788.maximumScore([10, -1, 3, -4, -5]), 17)
check("3788 sample2", S3788.maximumScore([-7, -5, 3]), -2)
check("3788 sample3", S3788.maximumScore([1, 1]), 0)
check("3788 all-neg", S3788.maximumScore([-5, -1, -9]), 4)
check("3788 big-vals", S3788.maximumScore([10 ** 9, -(10 ** 9), 10 ** 9]), 10 ** 9 - (-(10 ** 9)) + 10 ** 9 - 10 ** 9)
for t in range(250):
    n = rng.randint(2, 12)
    nums = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
    check(f"3788 rand{t}", S3788.maximumScore(nums), brute3788(nums))

# ---------------- 3789 ----------------
S3789 = load("3789-minimum-cost-to-acquire-required-items.py", "s3789")


def brute3789(c1, c2, cb, n1, n2):
    best = None
    for k in range(0, max(n1, n2) + 1):  # k shared items (may exceed min)
        for a in range(0, max(0, n1 - k) + 1):
            for b in range(0, max(0, n2 - k) + 1):
                if a + k >= n1 and b + k >= n2:
                    cost = k * cb + a * c1 + b * c2
                    best = cost if best is None else min(best, cost)
    return best


check("3789 sample1", S3789.minimumCost(3, 2, 1, 3, 2), 3)
check("3789 sample2", S3789.minimumCost(5, 4, 15, 2, 3), 22)
check("3789 sample3", S3789.minimumCost(5, 4, 15, 0, 0), 0)
check("3789 shared-cheap", S3789.minimumCost(10, 10, 1, 5, 5), 5)
check("3789 one-sided", S3789.minimumCost(3, 7, 100, 4, 0), 12)
for t in range(250):
    c1, c2, cb = (rng.randint(1, 10 ** 6) for _ in range(3))
    n1, n2 = rng.randint(0, 8), rng.randint(0, 8)
    check(f"3789 rand{t}", S3789.minimumCost(c1, c2, cb, n1, n2),
          brute3789(c1, c2, cb, n1, n2))

print(f"PYTHON: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
