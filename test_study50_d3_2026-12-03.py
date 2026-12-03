"""Test harness for LeetCode study-50 dispatch 3, 3 Dec 2026.
Problems: 3804, 3805, 3809, 3810, 3811 (Python twins) + C++ 3810 via g++
and JS 3811 via node. Each Python solution is checked against the real
statement samples and a brute-force reference on >=200 random cases
(including edge cases).
"""
import random
import subprocess
import sys
from itertools import combinations

sys.path.insert(0, "/home/hatch/workspace/leetcode-practice/medium")

from typing import List  # noqa: E402

import importlib.util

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

# ---------------- 3804 centeredSubarrays ----------------
m3804 = load("s3804", f"{BASE}/3804-number-of-centered-subarrays.py")
S3804 = m3804.Solution()

def brute3804(nums):
    n = len(nums)
    ans = 0
    for i in range(n):
        for j in range(i, n):
            sub = nums[i:j + 1]
            if sum(sub) in set(sub):
                ans += 1
    return ans

check("3804 sample1", S3804.centeredSubarrays([-1, 1, 0]), 5)
check("3804 sample2", S3804.centeredSubarrays([2, -3]), 2)
check("3804 n=1 zero", S3804.centeredSubarrays([0]), 1)
check("3804 n=1 neg", S3804.centeredSubarrays([-7]), 1)
check("3804 all zeros", S3804.centeredSubarrays([0, 0, 0, 0]), 10)
check("3804 all same", S3804.centeredSubarrays([3, 3, 3]), 3)
check("3804 no multi", S3804.centeredSubarrays([2, 4]), 2)
rng = random.Random(3804)
for _ in range(250):
    n = rng.randint(1, 12)
    nums = [rng.randint(-5, 5) for _ in range(n)]
    check(f"3804 rand {nums}", S3804.centeredSubarrays(nums), brute3804(nums))

# ---------------- 3805 countPairs ----------------
m3805 = load("s3805", f"{BASE}/3805-count-caesar-cipher-pairs.py")
S3805 = m3805.Solution()

def similar(a, b):
    if len(a) != len(b):
        return False
    shift = (ord(b[0]) - ord(a[0])) % 26
    return all((ord(b[i]) - ord(a[i])) % 26 == shift for i in range(len(a)))

def brute3805(words):
    return sum(1 for i, j in combinations(range(len(words)), 2)
               if similar(words[i], words[j]))

check("3805 sample1", S3805.countPairs(["fusion", "layout"]), 1)
check("3805 sample2", S3805.countPairs(["ab", "aa", "za", "aa"]), 2)
check("3805 single letters", S3805.countPairs(["a", "b", "c", "z"]), 6)
check("3805 diff lengths", S3805.countPairs(["ab", "abc", "cd"]), 1)
check("3805 empty list", S3805.countPairs([]), 0)
check("3805 one word", S3805.countPairs(["abc"]), 0)
rng = random.Random(3805)
for _ in range(250):
    n = rng.randint(0, 8)
    words = []
    for _ in range(n):
        m = rng.randint(1, 5)
        words.append("".join(rng.choice("abc") for _ in range(m)))
    check(f"3805 rand {words}", S3805.countPairs(words), brute3805(words))

# ---------------- 3809 bestTower ----------------
m3809 = load("s3809", f"{BASE}/3809-best-reachable-tower.py")
S3809 = m3809.Solution()

def brute3809(towers, center, radius):
    cx, cy = center
    reach = [(x, y, q) for x, y, q in towers
             if abs(x - cx) + abs(y - cy) <= radius]
    if not reach:
        return [-1, -1]
    mq = max(q for _, _, q in reach)
    return min([x, y] for x, y, q in reach if q == mq)

check("3809 sample1", S3809.bestTower([[1, 2, 5], [2, 1, 7], [3, 1, 9]], [1, 1], 2), [3, 1])
check("3809 sample2", S3809.bestTower([[1, 3, 4], [2, 2, 4], [4, 4, 7]], [0, 0], 5), [1, 3])
check("3809 sample3", S3809.bestTower([[5, 6, 8], [0, 3, 5]], [1, 2], 1), [-1, -1])
check("3809 tie lex", S3809.bestTower([[2, 2, 4], [1, 3, 4], [1, 2, 4]], [0, 0], 10), [1, 2])
check("3809 radius 0", S3809.bestTower([[0, 0, 9], [0, 0, 3]], [0, 0], 0), [0, 0])
check("3809 same coord diff q", S3809.bestTower([[1, 1, 1], [1, 1, 9]], [1, 1], 0), [1, 1])
rng = random.Random(3809)
for _ in range(250):
    n = rng.randint(1, 8)
    towers = [[rng.randint(0, 5), rng.randint(0, 5), rng.randint(0, 5)] for _ in range(n)]
    center = [rng.randint(0, 5), rng.randint(0, 5)]
    radius = rng.randint(0, 8)
    check(f"3809 rand {towers} {center} {radius}",
          S3809.bestTower(towers, center, radius), brute3809(towers, center, radius))

# ---------------- 3810 minOperations ----------------
m3810 = load("s3810", f"{BASE}/3810-minimum-operations-to-reach-target-array.py")
S3810 = m3810.Solution()

def brute3810(nums, target):
    # BFS over the operation: pick value x, fix every maximal run of x.
    from collections import deque
    start = tuple(nums)
    goal = tuple(target)
    if start == goal:
        return 0
    seen = {start}
    q = deque([(start, 0)])
    while q:
        cur, d = q.popleft()
        for x in set(cur):
            nxt = list(cur)
            i = 0
            while i < len(cur):
                if cur[i] == x:
                    j = i
                    while j < len(cur) and cur[j] == x:
                        nxt[j] = goal[j]
                        j += 1
                    i = j
                else:
                    i += 1
            t = tuple(nxt)
            if t == goal:
                return d + 1
            if t not in seen:
                seen.add(t)
                q.append((t, d + 1))
    return -1

check("3810 sample1", S3810.minOperations([1, 2, 3], [2, 1, 3]), 2)
check("3810 sample2", S3810.minOperations([4, 1, 4], [5, 1, 4]), 1)
check("3810 sample3", S3810.minOperations([7, 3, 7], [5, 5, 9]), 2)
check("3810 already equal", S3810.minOperations([1, 2, 3], [1, 2, 3]), 0)
check("3810 all same wrong", S3810.minOperations([1, 1, 1], [2, 2, 2]), 1)
check("3810 n=1", S3810.minOperations([5], [9]), 1)
rng = random.Random(3810)
for _ in range(250):
    n = rng.randint(1, 4)
    nums = [rng.randint(1, 3) for _ in range(n)]
    target = [rng.randint(1, 3) for _ in range(n)]
    check(f"3810 rand {nums} {target}",
          S3810.minOperations(nums, target), brute3810(nums, target))

# ---------------- 3811 alternatingXOR ----------------
m3811 = load("s3811", f"{BASE}/3811-number-of-alternating-xor-partitions.py")
S3811 = m3811.Solution()
MOD = 10 ** 9 + 7

def brute3811(nums, t1, t2):
    n = len(nums)
    ans = 0
    for mask in range(1 << (n - 1)) if n > 1 else range(1):
        cuts = [0] + [i + 1 for i in range(n - 1) if mask >> i & 1] + [n]
        ok = True
        for k in range(len(cuts) - 1):
            x = 0
            for v in nums[cuts[k]:cuts[k + 1]]:
                x ^= v
            if x != (t1 if k % 2 == 0 else t2):
                ok = False
                break
        if ok:
            ans += 1
    return ans % MOD

check("3811 sample1", S3811.alternatingXOR([2, 3, 1, 4], 1, 5), 1)
check("3811 sample2", S3811.alternatingXOR([1, 0, 0], 1, 0), 3)
check("3811 sample3", S3811.alternatingXOR([7], 1, 7), 0)
check("3811 single match", S3811.alternatingXOR([1], 1, 0), 1)
check("3811 all zeros t1=0", S3811.alternatingXOR([0, 0, 0], 0, 1), 1)
check("3811 no partition", S3811.alternatingXOR([1, 2, 3], 9, 8), 0)
rng = random.Random(3811)
for _ in range(250):
    n = rng.randint(1, 9)
    nums = [rng.randint(0, 7) for _ in range(n)]
    t1, t2 = rng.sample(range(0, 8), 2)
    check(f"3811 rand {nums} {t1} {t2}",
          S3811.alternatingXOR(nums, t1, t2), brute3811(nums, t1, t2))

# ---------------- C++ 3810 via g++ ----------------
cpp_src = open(f"{BASE}/3810-minimum-operations-to-reach-target-array.cpp").read()
# Remove header comment lines (// ...) for compilation.
cpp_body = "\n".join(l for l in cpp_src.splitlines() if not l.startswith("//"))
cpp_test = '#include <bits/stdc++.h>\nusing namespace std;\n' + cpp_body + r'''
int main() {
    Solution s;
    vector<int> a1{1,2,3}, b1{2,1,3};
    vector<int> a2{4,1,4}, b2{5,1,4};
    vector<int> a3{7,3,7}, b3{5,5,9};
    vector<int> a4{1,1,1}, b4{2,2,2};
    cout << s.minOperations(a1,b1) << " " << s.minOperations(a2,b2) << " "
         << s.minOperations(a3,b3) << " " << s.minOperations(a4,b4) << "\n";
    return 0;
}
'''
with open("/tmp/test3810.cpp", "w") as f:
    f.write(cpp_test)
r = subprocess.run(["g++", "-std=c++17", "-O2", "/tmp/test3810.cpp", "-o", "/tmp/test3810"],
                   capture_output=True, text=True)
if r.returncode != 0:
    failed += 1
    print("FAIL C++ 3810 compile:", r.stderr)
else:
    r = subprocess.run(["/tmp/test3810"], capture_output=True, text=True)
    check("C++ 3810 samples (2 1 2 1)", r.stdout.strip(), "2 1 2 1")

# ---------------- JavaScript 3811 via node ----------------
js_src = open(f"{BASE}/3811-number-of-alternating-xor-partitions.js").read()
js_body = "\n".join(l for l in js_src.splitlines() if not l.startswith("//"))
js_test = js_body + """
console.log([alternatingXOR([2,3,1,4],1,5), alternatingXOR([1,0,0],1,0), alternatingXOR([7],1,7), alternatingXOR([1],1,0)].join(" "));
"""
with open("/tmp/test3811.js", "w") as f:
    f.write(js_test)
r = subprocess.run(["node", "/tmp/test3811.js"], capture_output=True, text=True)
if r.returncode != 0:
    failed += 1
    print("FAIL JS 3811 run:", r.stderr)
else:
    check("JS 3811 samples (1 3 0 1)", r.stdout.strip(), "1 3 0 1")

print(f"\nTOTAL: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
