"""Test harness — LeetCode study-50, dispatch 2, 3 Dec 2026.
Filed Python solutions vs real statement samples + brute-force/random
cross-checks (>=200 random cases per problem, incl. edge cases).
C++ 3790 via g++; JavaScript 3795 via node; Rust 3799 via rustc;
TypeScript 3800 via node (types stripped). Go 3796 has no VM toolchain
— verified by the judge's Accepted verdict + code review vs the
tested Python twin.
"""
import heapq
import importlib.util
import itertools
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

BASE = "/home/hatch/workspace/leetcode-practice/medium"
rng = random.Random(20261203)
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


# ---------------- 3790 ----------------
S3790 = load("3790-smallest-all-ones-multiple.py", "s3790")


def brute3790(k):
    # Build the actual all-ones numbers (big ints) and test divisibility.
    n = 1
    for length in range(1, 20001):
        if n % k == 0:
            return length
        n = n * 10 + 1
    return -1


check("3790 sample1", S3790.minAllOneMultiple(3), 3)
check("3790 sample2", S3790.minAllOneMultiple(7), 6)
check("3790 sample3", S3790.minAllOneMultiple(2), -1)
check("3790 k=9", S3790.minAllOneMultiple(9), 9)
check("3790 k=11", S3790.minAllOneMultiple(11), 2)
check("3790 k=13", S3790.minAllOneMultiple(13), 6)
check("3790 k=19", S3790.minAllOneMultiple(19), 18)
check("3790 k=27", S3790.minAllOneMultiple(27), 27)
check("3790 k=37", S3790.minAllOneMultiple(37), 3)
check("3790 k=99", S3790.minAllOneMultiple(99), 18)
check("3790 k=999", S3790.minAllOneMultiple(999), 27)
check("3790 k=5", S3790.minAllOneMultiple(5), -1)
check("3790 k=10", S3790.minAllOneMultiple(10), -1)
check("3790 k=20", S3790.minAllOneMultiple(20), -1)
check("3790 k=25", S3790.minAllOneMultiple(25), -1)
for k in range(2, 301):
    check(f"3790 brute k={k}", S3790.minAllOneMultiple(k), brute3790(k))
for t in range(200):
    k = rng.randint(2, 5000)
    check(f"3790 rand{t} k={k}", S3790.minAllOneMultiple(k), brute3790(k))

# ---------------- 3795 ----------------
S3795 = load("3795-minimum-subarray-length-with-distinct-sum-at-least-k.py", "s3795")


def brute3795(nums, k):
    best = None
    n = len(nums)
    for i in range(n):
        seen = set()
        s = 0
        for j in range(i, n):
            if nums[j] not in seen:
                seen.add(nums[j])
                s += nums[j]
            if s >= k:
                best = j - i + 1 if best is None else min(best, j - i + 1)
                break
    return -1 if best is None else best


check("3795 sample1", S3795.minLength([2, 2, 3, 1], 4), 2)
check("3795 sample2", S3795.minLength([3, 2, 3, 4], 5), 2)
check("3795 sample3", S3795.minLength([5, 5, 4], 5), 1)
check("3795 single", S3795.minLength([7], 7), 1)
check("3795 single-miss", S3795.minLength([7], 8), -1)
check("3795 all-same", S3795.minLength([3, 3, 3, 3], 3), 1)
check("3795 k=1", S3795.minLength([1, 2, 3], 1), 1)
check("3795 impossible", S3795.minLength([1, 2, 3], 100), -1)
check("3795 whole-array", S3795.minLength([1, 2, 3], 6), 3)
for t in range(250):
    n = rng.randint(1, 12)
    nums = [rng.randint(1, 10) for _ in range(n)]
    k = rng.randint(1, 40)
    check(f"3795 rand{t}", S3795.minLength(nums, k), brute3795(nums, k))

# ---------------- 3796 ----------------
S3796 = load("3796-find-maximum-value-in-a-constrained-sequence.py", "s3796")


def brute3796(n, restrictions, diff):
    cap = {idx: v for idx, v in restrictions}
    best = [None]

    def rec(i, seq):
        if i == n:
            best[0] = max(seq) if best[0] is None else max(best[0], max(seq))
            return
        lo = 0 if i == 0 else max(0, seq[-1] - diff[i - 1])
        hi = 0 if i == 0 else seq[-1] + diff[i - 1]
        if i in cap:
            hi = min(hi, cap[i])
        for v in range(lo, hi + 1):
            rec(i + 1, seq + [v])

    rec(0, [])
    return best[0]


check("3796 sample1", S3796.findMaxVal(10, [[3, 1], [8, 1]], [2, 2, 3, 1, 4, 5, 1, 1, 2]), 6)
check("3796 sample2", S3796.findMaxVal(8, [[3, 2]], [3, 5, 2, 4, 2, 3, 1]), 12)
check("3796 n=2", S3796.findMaxVal(2, [[1, 5]], [3]), 3)
check("3796 tight", S3796.findMaxVal(3, [[1, 1], [2, 1]], [10, 10]), 1)
check("3796 no-restrict-effect", S3796.findMaxVal(4, [[3, 100]], [1, 1, 1]), 3)
for t in range(200):
    n = rng.randint(2, 5)
    diff = [rng.randint(1, 2) for _ in range(n - 1)]
    idxs = rng.sample(range(1, n), rng.randint(1, n - 1))
    restrictions = [[i, rng.randint(1, 4)] for i in idxs]
    check(f"3796 rand{t}", S3796.findMaxVal(n, restrictions, diff),
          brute3796(n, restrictions, diff))

# ---------------- 3799 ----------------
S3799 = load("3799-word-squares-ii.py", "s3799")


def brute3799(words):
    out = []
    n = len(words)
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for k in range(n):
                if k in (i, j):
                    continue
                for l in range(n):
                    if l in (i, j, k):
                        continue
                    top, left, right, bottom = words[i], words[j], words[k], words[l]
                    if (top[0] == left[0] and top[3] == right[0]
                            and bottom[0] == left[3] and bottom[3] == right[3]):
                        out.append([top, left, right, bottom])
    out.sort()
    return out


check("3799 sample1", S3799.wordSquares(["able", "area", "echo", "also"]),
      [["able", "area", "echo", "also"], ["area", "able", "also", "echo"]])
check("3799 sample2", S3799.wordSquares(["code", "cafe", "eden", "edge"]), [])
check("3799 all-same-letter", S3799.wordSquares(["aaaa", "aaab", "aaba", "abaa"]), brute3799(["aaaa", "aaab", "aaba", "abaa"]))
for t in range(200):
    m = rng.randint(4, 8)
    words = set()
    while len(words) < m:
        words.add("".join(rng.choice("abce") for _ in range(4)))
    words = sorted(words)
    check(f"3799 rand{t}", S3799.wordSquares(words), brute3799(words))
# Extra: every returned square must satisfy the corner rules and be sorted.
for t in range(50):
    m = rng.randint(4, 10)
    words = set()
    while len(words) < m:
        words.add("".join(rng.choice("abcde") for _ in range(4)))
    words = sorted(words)
    res = S3799.wordSquares(words)
    ok = res == sorted(res) and all(
        len(set(sq)) == 4 and sq[0][0] == sq[1][0] and sq[0][3] == sq[2][0]
        and sq[3][0] == sq[1][3] and sq[3][3] == sq[2][3] for sq in res)
    check(f"3799 validity{t}", ok, True)

# ---------------- 3800 ----------------
S3800 = load("3800-minimum-cost-to-make-two-binary-strings-equal.py", "s3800")


def brute3800(s, t, fc, sc, cc):
    # Dijkstra over (s, t) string pairs; all allowed operations.
    n = len(s)
    start = (s, t)
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, (a, b) = heapq.heappop(pq)
        if d != dist[(a, b)]:
            continue
        if a == b:
            return d
        # flip any bit in a or b
        for i in range(n):
            for which in (0, 1):
                lst = list(a if which == 0 else b)
                lst[i] = "1" if lst[i] == "0" else "0"
                ns = ("".join(lst), b) if which == 0 else (a, "".join(lst))
                nd = d + fc
                if nd < dist.get(ns, 10 ** 30):
                    dist[ns] = nd
                    heapq.heappush(pq, (nd, ns))
        # swap two positions within a or within b
        for which in (0, 1):
            base = a if which == 0 else b
            for i in range(n):
                for j in range(i + 1, n):
                    lst = list(base)
                    lst[i], lst[j] = lst[j], lst[i]
                    ns = ("".join(lst), b) if which == 0 else (a, "".join(lst))
                    nd = d + sc
                    if nd < dist.get(ns, 10 ** 30):
                        dist[ns] = nd
                        heapq.heappush(pq, (nd, ns))
        # cross swap at the same index
        for i in range(n):
            la, lb = list(a), list(b)
            la[i], lb[i] = lb[i], la[i]
            ns = ("".join(la), "".join(lb))
            nd = d + cc
            if nd < dist.get(ns, 10 ** 30):
                dist[ns] = nd
                heapq.heappush(pq, (nd, ns))
    return None


check("3800 sample1", S3800.minimumCost("01000", "10111", 10, 2, 2), 16)
check("3800 sample2", S3800.minimumCost("001", "110", 2, 100, 100), 6)
check("3800 sample3", S3800.minimumCost("1010", "1010", 5, 5, 5), 0)
check("3800 n=1 flip", S3800.minimumCost("0", "1", 3, 9, 9), 3)
check("3800 n=1 cross", S3800.minimumCost("0", "1", 100, 100, 2), 100)
check("3800 all-mismatch", S3800.minimumCost("0000", "1111", 5, 1, 1), 4)
for t in range(200):
    n = rng.randint(1, 5)
    s = "".join(rng.choice("01") for _ in range(n))
    tstr = "".join(rng.choice("01") for _ in range(n))
    fc, sc, cc = (rng.randint(1, 10) for _ in range(3))
    check(f"3800 rand{t}", S3800.minimumCost(s, tstr, fc, sc, cc),
          brute3800(s, tstr, fc, sc, cc))
for t in range(10):
    n = 6
    s = "".join(rng.choice("01") for _ in range(n))
    tstr = "".join(rng.choice("01") for _ in range(n))
    fc, sc, cc = (rng.randint(1, 10) for _ in range(3))
    check(f"3800 rand6-{t}", S3800.minimumCost(s, tstr, fc, sc, cc),
          brute3800(s, tstr, fc, sc, cc))

print(f"PYTHON: {passed} passed, {failed} failed")
py_passed, py_failed = passed, failed

# ---------------- C++ 3790 via g++ ----------------
cpp_passed = cpp_failed = 0
with tempfile.TemporaryDirectory() as td:
    driver = os.path.join(td, "drv3790.cpp")
    shutil.copy(f"{BASE}/3790-smallest-all-ones-multiple.cpp",
                os.path.join(td, "3790-smallest-all-ones-multiple.cpp"))
    with open(driver, "w") as f:
        f.write('#include <bits/stdc++.h>\nusing namespace std;\n')
        f.write('#include "3790-smallest-all-ones-multiple.cpp"\n')
        f.write("int main(){int k;while(std::cin>>k){Solution s;"
                "std::cout<<s.minAllOneMultiple(k)<<'\\n';}return 0;}\n")
    exe = os.path.join(td, "drv3790")
    r = subprocess.run(["g++", "-std=c++17", "-O2", driver, "-o", exe],
                       capture_output=True, text=True, cwd=BASE)
    if r.returncode != 0:
        print("C++ compile FAILED:", r.stderr[:2000])
        cpp_failed += 1
    else:
        cases = list(range(2, 301)) + [rng.randint(2, 5000) for _ in range(100)]
        inp = "\n".join(map(str, cases))
        r = subprocess.run([exe], input=inp, capture_output=True, text=True)
        outs = r.stdout.strip().split("\n")
        for k, got in zip(cases, outs):
            want = S3790.minAllOneMultiple(k)  # already brute-verified above
            if int(got) == want:
                cpp_passed += 1
            else:
                cpp_failed += 1
                print(f"FAIL C++ 3790 k={k}: got {got}, want {want}")
print(f"C++ 3790: {cpp_passed} passed, {cpp_failed} failed")
passed += cpp_passed
failed += cpp_failed

# ---------------- JavaScript 3795 via node ----------------
js_passed = js_failed = 0
js_cases = [([2, 2, 3, 1], 4), ([3, 2, 3, 4], 5), ([5, 5, 4], 5),
            ([7], 8), ([1, 2, 3], 100)]
for _ in range(200):
    n = rng.randint(1, 12)
    js_cases.append(([rng.randint(1, 10) for _ in range(n)], rng.randint(1, 40)))
with tempfile.TemporaryDirectory() as td:
    src = open(f"{BASE}/3795-minimum-subarray-length-with-distinct-sum-at-least-k.js").read()
    src = re.sub(r"^//.*$", "", src, flags=re.M)
    driver = os.path.join(td, "drv3795.js")
    with open(driver, "w") as f:
        f.write(src + "\n")
        f.write("const fs=require('fs');const cases=JSON.parse(fs.readFileSync(0,'utf8'));\n")
        f.write("console.log(JSON.stringify(cases.map(([nums,k])=>minLength(nums,k))));\n")
    r = subprocess.run(["node", driver], input=json.dumps(js_cases),
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("JS run FAILED:", r.stderr[:2000])
        js_failed += 1
    else:
        outs = json.loads(r.stdout)
        for (nums, k), got in zip(js_cases, outs):
            want = brute3795(nums, k)
            if got == want:
                js_passed += 1
            else:
                js_failed += 1
                print(f"FAIL JS 3795 {nums} k={k}: got {got}, want {want}")
print(f"JS 3795: {js_passed} passed, {js_failed} failed")
passed += js_passed
failed += js_failed

# ---------------- Rust 3799 via rustc ----------------
rs_passed = rs_failed = 0
rs_cases = [
    (["able", "area", "echo", "also"],
     [["able", "area", "echo", "also"], ["area", "able", "also", "echo"]]),
    (["code", "cafe", "eden", "edge"], []),
]
for _ in range(30):
    m = rng.randint(4, 8)
    words = set()
    while len(words) < m:
        words.add("".join(rng.choice("abce") for _ in range(4)))
    rs_cases.append((sorted(words), brute3799(sorted(words))))
with tempfile.TemporaryDirectory() as td:
    src = open(f"{BASE}/3799-word-squares-ii.rs").read()
    src = re.sub(r"^//.*$", "", src, flags=re.M)
    driver = os.path.join(td, "drv3799.rs")
    with open(driver, "w") as f:
        f.write("struct Solution;\n" + src + "\n")
        f.write("fn main(){\n")
        for i, (words, _want) in enumerate(rs_cases):
            arr = ", ".join(f'"{w}".to_string()' for w in words)
            f.write(f'let r{i}=Solution::word_squares(vec![{arr}]);\n')
            f.write(f'println!("{{}}", r{i}.iter().map(|sq| sq.join(",")).collect::<Vec<_>>().join(";"));\n')
        f.write("}\n")
    exe = os.path.join(td, "drv3799")
    r = subprocess.run(["/home/hatch/.cargo/bin/rustc", "-O", driver, "-o", exe],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("Rust compile FAILED:", r.stderr[:2000])
        rs_failed += 1
    else:
        r = subprocess.run([exe], capture_output=True, text=True)
        lines = r.stdout.strip().split("\n") if r.stdout.strip() else []
        for (words, want), line in zip(rs_cases, lines):
            got = [sq.split(",") for sq in line.split(";")] if line else []
            if got == want:
                rs_passed += 1
            else:
                rs_failed += 1
                print(f"FAIL Rust 3799 {words}: got {got}, want {want}")
print(f"Rust 3799: {rs_passed} passed, {rs_failed} failed")
passed += rs_passed
failed += rs_failed

# ---------------- TypeScript 3800 via node (types stripped) ----------------
ts_passed = ts_failed = 0
ts_cases = [("01000", "10111", 10, 2, 2), ("001", "110", 2, 100, 100),
            ("1010", "1010", 5, 5, 5), ("0", "1", 3, 9, 9), ("0000", "1111", 5, 1, 1)]
for _ in range(200):
    n = rng.randint(1, 5)
    ts_cases.append(("".join(rng.choice("01") for _ in range(n)),
                     "".join(rng.choice("01") for _ in range(n)),
                     rng.randint(1, 10), rng.randint(1, 10), rng.randint(1, 10)))
with tempfile.TemporaryDirectory() as td:
    src = open(f"{BASE}/3800-minimum-cost-to-make-two-binary-strings-equal.ts").read()
    src = re.sub(r"^//.*$", "", src, flags=re.M)
    src = re.sub(r": (string|number)(\[\])?", "", src)
    driver = os.path.join(td, "drv3800.js")
    with open(driver, "w") as f:
        f.write(src + "\n")
        f.write("const fs=require('fs');const cases=JSON.parse(fs.readFileSync(0,'utf8'));\n")
        f.write("console.log(JSON.stringify(cases.map(([s,t,fc,sc,cc])=>minimumCost(s,t,fc,sc,cc))));\n")
    r = subprocess.run(["node", driver], input=json.dumps(ts_cases),
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("TS run FAILED:", r.stderr[:2000])
        ts_failed += 1
    else:
        outs = json.loads(r.stdout)
        for (s, t, fc, sc, cc), got in zip(ts_cases, outs):
            want = brute3800(s, t, fc, sc, cc)
            if got == want:
                ts_passed += 1
            else:
                ts_failed += 1
                print(f"FAIL TS 3800 {s} {t}: got {got}, want {want}")
print(f"TS 3800: {ts_passed} passed, {ts_failed} failed")
passed += ts_passed
failed += ts_failed

print(f"TOTAL: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
