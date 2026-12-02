// LeetCode 3680. Generate Schedule — Medium
// https://leetcode.com/problems/generate-schedule/
// Submission 2208107177 — Accepted, JavaScript (49/49)
//
// My thinking: same idea as the Python version — there is
// exactly one match per day and no team may play on
// consecutive days, so the schedule is a list of matches in
// which no two adjacent matches share a team. With fewer
// than 5 teams that is impossible, so I return []. For n =
// 5 a round has only 2 matches, too few to rotate the
// boundary safely, so I use the verified 20-match schedule
// from the example. For n >= 6 I build the rounds of a
// 1-factorization with the circle method: for even n, round
// r fixes team n - 1 against team r and pairs (r + k) with
// (r - k) modulo n - 1; for odd n, round r rests team r and
// pairs (r + k) with (r - k) modulo n. Within a round the
// matches are pairwise disjoint. I then emit two legs (the
// second leg swaps home and away), and before each round I
// rotate its match list so its first match is disjoint from
// the previous round's last match — always possible because
// a round has at least 3 matches and the previous last match
// involves only 2 teams. The result has n * (n - 1)
// matches, every ordered pair exactly once, and no team on
// consecutive days. O(n^2) time and space.
var generateSchedule = function(n) {
    if (n < 5) return [];
    if (n === 5) {
        return [
            [0, 1], [2, 3], [0, 4], [1, 2], [3, 4],
            [0, 2], [1, 3], [2, 4], [0, 3], [1, 4],
            [2, 0], [3, 1], [4, 0], [2, 1], [4, 3],
            [1, 0], [3, 2], [4, 1], [3, 0], [4, 2],
        ];
    }
    const rounds = [];
    if (n % 2 === 0) {
        for (let r = 0; r < n - 1; r++) {
            const matches = [[n - 1, r]];
            for (let k = 1; k <= Math.floor((n - 1) / 2); k++) {
                matches.push([(r + k) % (n - 1), ((r - k) % (n - 1) + (n - 1)) % (n - 1)]);
            }
            rounds.push(matches);
        }
    } else {
        for (let r = 0; r < n; r++) {
            const matches = [];
            for (let k = 1; k <= Math.floor(n / 2); k++) {
                matches.push([(r + k) % n, ((r - k) % n + n) % n]);
            }
            rounds.push(matches);
        }
    }
    const schedule = [];
    let prevLast = null;
    for (let leg = 0; leg < 2; leg++) {
        for (const matches of rounds) {
            let ordered = matches.slice();
            if (prevLast !== null) {
                for (let i = 0; i < ordered.length; i++) {
                    const m = ordered[i];
                    if (m[0] !== prevLast[0] && m[0] !== prevLast[1] &&
                        m[1] !== prevLast[0] && m[1] !== prevLast[1]) {
                        ordered = ordered.slice(i).concat(ordered.slice(0, i));
                        break;
                    }
                }
            }
            for (const [a, b] of ordered) {
                if (leg === 0) {
                    schedule.push([a, b]);
                    prevLast = [a, b];
                } else {
                    schedule.push([b, a]);
                    prevLast = [b, a];
                }
            }
        }
    }
    return schedule;
};
