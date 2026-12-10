// LeetCode 551. Student Attendance Record I — Easy
// https://leetcode.com/problems/student-attendance-record-i/
// Submission 2213556640 — Accepted, TypeScript

// My thinking: A student is rewarded unless they were absent twice or
// more, or late three days in a row. So I just count the A's and check
// whether "LLL" appears anywhere in the record.
function checkRecord(s: string): boolean {
    const absent = s.split("").filter((c) => c === "A").length;
    return absent < 2 && !s.includes("LLL");
}
